class SymptomChecker {
    constructor() {
        this.apiBaseUrl = 'http://localhost:5000/api';
        this.initializeEventListeners();
    }

    initializeEventListeners() {
        const form = document.getElementById('symptomForm');
        const loadHistoryBtn = document.getElementById('loadHistoryBtn');

        form.addEventListener('submit', (e) => this.handleSymptomSubmission(e));
        loadHistoryBtn.addEventListener('click', () => this.loadConsultationHistory());
    }

    async handleSymptomSubmission(event) {
        event.preventDefault();

        const symptomsTextarea = document.getElementById('symptoms');
        const symptoms = symptomsTextarea.value.trim();

        if (!symptoms) {
            this.showError('Please describe your symptoms before analyzing.');
            return;
        }

        this.setLoadingState(true);

        try {
            const response = await fetch(`${this.apiBaseUrl}/analyze-symptoms`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ symptoms })
            });

            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            const data = await response.json();
            this.displayResults(data);

        } catch (error) {
            console.error('Error analyzing symptoms:', error);
            this.showError('Unable to analyze symptoms. Please check your connection and try again.');
        } finally {
            this.setLoadingState(false);
        }
    }

    async loadConsultationHistory() {
        try {
            const response = await fetch(`${this.apiBaseUrl}/history`);

            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            const consultations = await response.json();
            this.displayHistory(consultations);

        } catch (error) {
            console.error('Error loading history:', error);
            this.showError('Unable to load consultation history.');
        }
    }

    displayResults(data) {
        const resultsSection = document.getElementById('resultsSection');
        const resultContent = document.getElementById('resultContent');

        let html = `
            <div class="result-item">
                <h4>📋 Symptoms Analyzed</h4>
                <p>${data.symptoms}</p>
            </div>
        `;

        if (data.conditions) {
            html += `
                <div class="result-item">
                    <h4>🔍 Possible Conditions</h4>
                    <div class="conditions-text">${this.formatText(data.conditions)}</div>
                </div>
            `;
        }

        if (data.recommendations) {
            html += `
                <div class="result-item">
                    <h4>💡 Recommendations</h4>
                    <div class="recommendations-text">${this.formatText(data.recommendations)}</div>
                </div>
            `;
        }

        html += `
            <div class="result-item emergency-warning">
                <h4>🚨 Important Notice</h4>
                <p>Seek immediate medical attention if you experience severe symptoms, difficulty breathing, chest pain, or if your condition worsens rapidly.</p>
            </div>

            <div class="disclaimer-box">
                <strong>⚠️ Medical Disclaimer:</strong> ${data.disclaimer || 'This analysis is for educational purposes only and should not replace professional medical advice.'}
            </div>
        `;

        resultContent.innerHTML = html;
        resultsSection.style.display = 'block';
        resultsSection.scrollIntoView({ behavior: 'smooth' });
    }

    displayHistory(consultations) {
        const historyList = document.getElementById('historyList');

        if (!consultations || consultations.length === 0) {
            historyList.innerHTML = '<p>No consultation history available.</p>';
            return;
        }

        const html = consultations.map(consultation => `
            <div class="history-item">
                <div class="timestamp">${new Date(consultation.timestamp).toLocaleString()}</div>
                <div class="symptoms"><strong>Symptoms:</strong> ${consultation.symptoms}</div>
            </div>
        `).join('');

        historyList.innerHTML = html;
    }

    formatText(text) {
        if (!text) return '';

        // Convert bullet points and line breaks to HTML
        return text
            .replace(/\n/g, '<br>')
            .replace(/- /g, '• ')
            .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
    }

    setLoadingState(isLoading) {
        const analyzeBtn = document.getElementById('analyzeBtn');
        const btnText = document.getElementById('btnText');
        const loadingSpinner = document.getElementById('loadingSpinner');

        if (isLoading) {
            analyzeBtn.disabled = true;
            btnText.textContent = 'Analyzing...';
            loadingSpinner.style.display = 'inline-block';
        } else {
            analyzeBtn.disabled = false;
            btnText.textContent = 'Analyze Symptoms';
            loadingSpinner.style.display = 'none';
        }
    }

    showError(message) {
        const resultsSection = document.getElementById('resultsSection');
        const resultContent = document.getElementById('resultContent');

        resultContent.innerHTML = `
            <div class="result-item emergency-warning">
                <h4>❌ Error</h4>
                <p>${message}</p>
            </div>
        `;

        resultsSection.style.display = 'block';
        resultsSection.scrollIntoView({ behavior: 'smooth' });
    }
}

// Initialize the application when the page loads
document.addEventListener('DOMContentLoaded', () => {
    new SymptomChecker();
});