# Healthcare Symptom Checker

A comprehensive healthcare symptom analysis tool that uses AI to provide educational information about possible conditions and recommendations based on user-described symptoms.

## ⚠️ Important Disclaimer

**This application is for educational purposes only and should not be used as a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of qualified healthcare providers with any questions you may have regarding a medical condition.**

## 🎯 Project Objective

Create an intelligent symptom checker that:
- Accepts user-described symptoms as input
- Provides possible conditions and recommendations as output
- Maintains consultation history
- Includes appropriate medical disclaimers and safety measures

## 🚀 Features

### Core Functionality
- **Symptom Analysis**: Input symptoms in natural language and receive AI-powered analysis
- **Condition Suggestions**: Get educational information about possible conditions
- **Medical Recommendations**: Receive general health recommendations and next steps
- **Emergency Guidance**: Clear indicators for when to seek immediate medical attention
- **Consultation History**: Track previous symptom analyses

### Technical Features
- **REST API Backend**: Flask-based API with SQLite database
- **LLM Integration**: OpenAI GPT integration for intelligent analysis
- **Responsive Frontend**: Clean, mobile-friendly web interface
- **Data Persistence**: SQLite database for storing consultation history
- **CORS Enabled**: Cross-origin resource sharing for frontend-backend communication

## 🛠️ Technology Stack

### Backend
- **Python 3.8+**
- **Flask** - Web framework
- **SQLite** - Database for storing consultations
- **OpenAI API** - Large Language Model for symptom analysis
- **Flask-CORS** - Cross-origin resource sharing

### Frontend
- **HTML5** - Semantic markup
- **CSS3** - Modern styling with animations
- **Vanilla JavaScript** - Interactive functionality
- **Responsive Design** - Mobile-first approach

## 📁 Project Structure

```
healthcare-symptom-checker/
├── backend/
│   ├── app.py                 # Main Flask application
│   ├── database.py           # Database operations
│   ├── llm_service.py        # LLM integration service
│   ├── requirements.txt      # Python dependencies
│   └── .env.example         # Environment variables template
├── frontend/
│   ├── index.html           # Main HTML file
│   ├── styles.css          # Styling
│   └── script.js           # Frontend JavaScript
└── README.md               # Project documentation
```

## 🔧 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- OpenAI API key
- Modern web browser

### Backend Setup

1. **Clone and navigate to the project:**
   ```bash
   cd healthcare-symptom-checker/backend
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv

   # On Windows
   venv\Scripts\activate

   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   ```bash
   cp .env.example .env
   ```
   Edit `.env` and add your OpenAI API key:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ```

5. **Run the backend server:**
   ```bash
   python app.py
   ```
   The backend will be available at `http://localhost:5000`

### Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd ../frontend
   ```

2. **Serve the frontend:**

   **Option 1: Using Python's built-in server:**
   ```bash
   python -m http.server 3000
   ```

   **Option 2: Using Node.js (if available):**
   ```bash
   npx serve .
   ```

   **Option 3: Open directly in browser:**
   Simply open `index.html` in your web browser

3. **Access the application:**
   Visit `http://localhost:3000` (or the URL provided by your chosen method)

## 🎮 Usage Guide

### Basic Usage

1. **Open the application** in your web browser
2. **Describe your symptoms** in the text area (be as detailed as possible)
3. **Click "Analyze Symptoms"** to get AI-powered analysis
4. **Review the results** which include:
   - Possible conditions
   - General recommendations
   - Emergency warning signs
   - Medical disclaimer

### Advanced Features

- **View History**: Click "Load History" to see previous consultations
- **Emergency Guidance**: Pay attention to red-flagged emergency indicators
- **Detailed Descriptions**: More detailed symptom descriptions yield better analysis

## 🔌 API Documentation

### Endpoints

#### POST `/api/analyze-symptoms`
Analyzes user-provided symptoms and returns possible conditions and recommendations.

**Request Body:**
```json
{
  "symptoms": "headache, fever, nausea for 2 days"
}
```

**Response:**
```json
{
  "symptoms": "headache, fever, nausea for 2 days",
  "conditions": "Possible conditions analysis...",
  "recommendations": "General recommendations...",
  "disclaimer": "Educational purposes disclaimer..."
}
```

#### GET `/api/history`
Retrieves recent consultation history.

**Response:**
```json
[
  {
    "id": 1,
    "symptoms": "headache, fever",
    "conditions": "...",
    "recommendations": "...",
    "timestamp": "2023-10-15 14:30:00"
  }
]
```

#### GET `/health`
Health check endpoint for API status.

**Response:**
```json
{
  "status": "healthy",
  "message": "Healthcare Symptom Checker API is running"
}
```

## 🔒 Safety Features

### Medical Safety
- **Prominent Disclaimers**: Clear educational-only messaging
- **Emergency Indicators**: Guidance for when to seek immediate care
- **No Diagnosis Claims**: Explicitly avoids providing medical diagnoses
- **Professional Referrals**: Consistently recommends consulting healthcare providers

### Technical Safety
- **Input Validation**: Sanitizes and validates user input
- **Error Handling**: Graceful error handling with user-friendly messages
- **Rate Limiting**: (Recommended for production deployment)
- **CORS Configuration**: Secure cross-origin requests

## 📊 Database Schema

### Consultations Table
```sql
CREATE TABLE consultations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    symptoms TEXT NOT NULL,
    conditions TEXT NOT NULL,
    recommendations TEXT NOT NULL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

### Feedback Table (Optional)
```sql
CREATE TABLE feedback (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    consultation_id INTEGER,
    rating INTEGER,
    comments TEXT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (consultation_id) REFERENCES consultations (id)
);
```

## 🚀 Deployment

### Local Development
Follow the installation steps above for local development.

### Production Deployment

#### Backend (Flask)
- Use a WSGI server like Gunicorn
- Configure environment variables securely
- Set up proper logging
- Implement rate limiting
- Use a production database (PostgreSQL recommended)

#### Frontend
- Deploy to static hosting (Netlify, Vercel, GitHub Pages)
- Update API endpoint URLs for production
- Enable HTTPS
- Configure CDN for better performance

#### Example Production Commands:
```bash
# Install Gunicorn
pip install gunicorn

# Run with Gunicorn
gunicorn --bind 0.0.0.0:5000 app:app
```

## 🧪 Testing

### Manual Testing Scenarios
1. **Basic Symptom Analysis**: Test with common symptoms
2. **Complex Symptom Sets**: Test with multiple, varied symptoms
3. **Edge Cases**: Test with minimal or unusual input
4. **History Functionality**: Verify consultation storage and retrieval
5. **Error Handling**: Test with invalid input or API failures

### API Testing with curl
```bash
# Test symptom analysis
curl -X POST http://localhost:5000/api/analyze-symptoms \
  -H "Content-Type: application/json" \
  -d '{"symptoms": "headache and fever"}'

# Test history endpoint
curl http://localhost:5000/api/history

# Test health check
curl http://localhost:5000/health
```

## 🔧 Troubleshooting

### Common Issues

#### Backend Issues
- **OpenAI API Key**: Ensure valid API key in `.env` file
- **Dependencies**: Make sure all required packages are installed
- **Port Conflicts**: Change port if 5000 is already in use
- **Database**: Check SQLite file permissions

#### Frontend Issues
- **CORS Errors**: Ensure backend CORS is properly configured
- **API Connection**: Verify backend is running on correct port
- **Browser Compatibility**: Test with modern browsers

#### API Issues
- **Rate Limits**: OpenAI API has rate limits; implement retry logic
- **Response Parsing**: Handle malformed API responses gracefully
- **Network Issues**: Implement proper timeout and error handling

## 🎯 Evaluation Criteria

This project addresses the following evaluation focus areas:

1. **Correctness**: Accurate symptom analysis and appropriate responses
2. **LLM Reasoning Quality**: Well-structured prompts and response parsing
3. **Safety Disclaimers**: Comprehensive medical disclaimers and warnings
4. **Code Design**: Clean, maintainable, and well-documented code

## 📝 Future Enhancements

### Planned Features
- **User Authentication**: Personal health tracking
- **Multilingual Support**: Analysis in multiple languages
- **Advanced Analytics**: Trend analysis and reporting
- **Integration APIs**: Connect with health services
- **Mobile App**: Native mobile applications
- **Voice Input**: Speech-to-text symptom description

### Technical Improvements
- **Caching**: Redis for improved performance
- **Monitoring**: Application performance monitoring
- **Testing**: Comprehensive test suite
- **CI/CD**: Automated deployment pipeline
- **Security**: Enhanced security measures

## 📄 License

This project is for educational purposes. Please ensure compliance with medical regulations and OpenAI's usage policies in any production deployment.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Implement your changes
4. Add appropriate tests
5. Update documentation
6. Submit a pull request

## 📞 Support

For issues, questions, or contributions, please:
1. Check the troubleshooting section
2. Review existing issues
3. Create a new issue with detailed information
4. Include relevant logs and error messages

---

**Remember: This is an educational tool. Always consult qualified healthcare professionals for medical advice, diagnosis, or treatment.**
