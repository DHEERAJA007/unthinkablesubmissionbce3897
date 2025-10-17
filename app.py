from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
import openai
from datetime import datetime
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)

# Configure OpenAI API key
openai.api_key = os.getenv('OPENAI_API_KEY')

# Database initialization
def init_database():
    conn = sqlite3.connect('symptom_checker.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS consultations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            symptoms TEXT NOT NULL,
            conditions TEXT NOT NULL,
            recommendations TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    conn.commit()
    conn.close()

def get_llm_analysis(symptoms):
    try:
        prompt = f'''
        Based on the following symptoms, provide an analysis for educational purposes only:

        Symptoms: {symptoms}

        Please provide:
        1. Possible conditions (3-5 most likely)
        2. Recommended next steps
        3. When to seek immediate medical attention

        IMPORTANT DISCLAIMER: This is for educational purposes only and should not replace professional medical advice. Always consult with a healthcare provider for proper diagnosis and treatment.

        Format your response as:
        POSSIBLE CONDITIONS:
        - [List conditions with brief descriptions]

        RECOMMENDATIONS:
        - [List recommended actions]

        SEEK IMMEDIATE ATTENTION IF:
        - [List red flag symptoms]
        '''

        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=500,
            temperature=0.3
        )

        return response.choices[0].message.content
    except Exception as e:
        return f"Error generating analysis: {str(e)}"

@app.route('/api/analyze-symptoms', methods=['POST'])
def analyze_symptoms():
    try:
        data = request.get_json()
        symptoms = data.get('symptoms', '')

        if not symptoms:
            return jsonify({'error': 'Symptoms are required'}), 400

        # Get LLM analysis
        analysis = get_llm_analysis(symptoms)

        # Parse the analysis
        parts = analysis.split('RECOMMENDATIONS:')
        if len(parts) == 2:
            conditions = parts[0].replace('POSSIBLE CONDITIONS:', '').strip()
            recommendations = parts[1].strip()
        else:
            conditions = analysis
            recommendations = "Please consult a healthcare provider for personalized recommendations."

        # Save to database
        conn = sqlite3.connect('symptom_checker.db')
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO consultations (symptoms, conditions, recommendations)
            VALUES (?, ?, ?)
        ''', (symptoms, conditions, recommendations))
        conn.commit()
        conn.close()

        return jsonify({
            'symptoms': symptoms,
            'conditions': conditions,
            'recommendations': recommendations,
            'disclaimer': 'This analysis is for educational purposes only. Always consult with a healthcare provider for proper medical advice.'
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/history', methods=['GET'])
def get_consultation_history():
    try:
        conn = sqlite3.connect('symptom_checker.db')
        cursor = conn.cursor()
        cursor.execute('''
            SELECT id, symptoms, conditions, recommendations, timestamp
            FROM consultations
            ORDER BY timestamp DESC
            LIMIT 10
        ''')

        consultations = []
        for row in cursor.fetchall():
            consultations.append({
                'id': row[0],
                'symptoms': row[1],
                'conditions': row[2],
                'recommendations': row[3],
                'timestamp': row[4]
            })

        conn.close()
        return jsonify(consultations)

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy', 'message': 'Healthcare Symptom Checker API is running'})

if __name__ == '__main__':
    init_database()
    app.run(debug=True, host='0.0.0.0', port=5000)
