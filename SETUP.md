
# 🏥 Healthcare Symptom Checker - Setup Instructions

## Quick Start (5-minute setup)

### 1. Backend Setup
```bash
cd healthcare-symptom-checker/backend
python -m venv venv
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate
pip install -r requirements.txt

# Create .env file and add your OpenAI API key
cp .env.example .env
# Edit .env and add: OPENAI_API_KEY=your_key_here

python app.py
# Backend runs on http://localhost:5000
```

### 2. Frontend Setup
```bash
cd ../frontend
python -m http.server 3000
# Frontend runs on http://localhost:3000
```

### 3. Get OpenAI API Key
1. Go to https://platform.openai.com/api-keys
2. Create a new API key
3. Add it to your .env file

## Project Features
✅ AI-powered symptom analysis using OpenAI GPT
✅ Comprehensive medical disclaimers and safety warnings
✅ Consultation history with SQLite database
✅ Responsive web interface with modern design
✅ RESTful API with proper error handling
✅ Emergency guidance and red-flag indicators
✅ Educational focus with professional medical referrals

## Files Created
- Backend: Flask API with OpenAI integration
- Frontend: HTML/CSS/JS responsive interface  
- Database: SQLite with consultation storage
- Documentation: Comprehensive README
- Configuration: Environment setup files

Ready for immediate use and further development!
