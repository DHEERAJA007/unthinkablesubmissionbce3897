import openai
import os
from dotenv import load_dotenv

load_dotenv()

class LLMService:
    def __init__(self):
        openai.api_key = os.getenv('OPENAI_API_KEY')

    def analyze_symptoms(self, symptoms):
        try:
            prompt = self._create_analysis_prompt(symptoms)

            response = openai.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=600,
                temperature=0.3
            )

            return self._parse_response(response.choices[0].message.content)
        except Exception as e:
            return {
                'error': f"Error generating analysis: {str(e)}",
                'conditions': [],
                'recommendations': [],
                'emergency_signs': []
            }

    def _create_analysis_prompt(self, symptoms):
        return f'''
        As a medical education assistant, analyze the following symptoms and provide educational information:

        Symptoms: {symptoms}

        Please provide a structured response with:

        1. POSSIBLE CONDITIONS (3-5 most likely conditions with brief descriptions)
        2. GENERAL RECOMMENDATIONS (lifestyle, self-care, when to see a doctor)
        3. SEEK IMMEDIATE ATTENTION IF (red flag symptoms requiring emergency care)

        IMPORTANT: This is for educational purposes only. Include appropriate medical disclaimers.

        Format your response exactly as:

        POSSIBLE CONDITIONS:
        - Condition 1: Brief description and likelihood
        - Condition 2: Brief description and likelihood
        - Condition 3: Brief description and likelihood

        GENERAL RECOMMENDATIONS:
        - Recommendation 1
        - Recommendation 2
        - Recommendation 3

        SEEK IMMEDIATE ATTENTION IF:
        - Emergency sign 1
        - Emergency sign 2
        - Emergency sign 3

        MEDICAL DISCLAIMER: This information is for educational purposes only and should not replace professional medical advice, diagnosis, or treatment. Always seek the advice of qualified healthcare providers.
        '''

    def _parse_response(self, response):
        try:
            sections = response.split('GENERAL RECOMMENDATIONS:')
            conditions_section = sections[0].replace('POSSIBLE CONDITIONS:', '').strip()

            remaining = sections[1] if len(sections) > 1 else ""
            emergency_split = remaining.split('SEEK IMMEDIATE ATTENTION IF:')
            recommendations_section = emergency_split[0].strip()

            emergency_section = emergency_split[1] if len(emergency_split) > 1 else ""
            emergency_section = emergency_section.split('MEDICAL DISCLAIMER:')[0].strip()

            return {
                'conditions': [line.strip() for line in conditions_section.split('\n') if line.strip() and line.strip().startswith('-')],
                'recommendations': [line.strip() for line in recommendations_section.split('\n') if line.strip() and line.strip().startswith('-')],
                'emergency_signs': [line.strip() for line in emergency_section.split('\n') if line.strip() and line.strip().startswith('-')],
                'disclaimer': 'This information is for educational purposes only and should not replace professional medical advice, diagnosis, or treatment.'
            }
        except:
            # Fallback parsing
            lines = response.split('\n')
            return {
                'conditions': response,
                'recommendations': "Please consult a healthcare provider for personalized recommendations.",
                'emergency_signs': "Seek immediate medical attention if symptoms worsen or you feel unwell.",
                'disclaimer': 'This information is for educational purposes only.'
            }
