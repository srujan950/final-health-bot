from flask import Flask, render_template, request
from ai_handler import configure_ai_model, get_symptom_analysis

# Initialize the Flask app
app = Flask(__name__)

# Configure the AI model at startup
try:
    configure_ai_model()
except ValueError as e:
    print(f"CRITICAL ERROR: Could not configure AI model. {e}")
    print("Please ensure your .env file is correct and contains a valid API key.")

@app.route('/', methods=['GET', 'POST'])
def home():
    analysis_result = None
    if request.method == 'POST':
        symptoms = request.form['symptoms']
        if symptoms:
            # Get analysis from the AI handler
            analysis_result = get_symptom_analysis(symptoms)
    return render_template('index.html', analysis_result=analysis_result)

if __name__ == '__main__':
    # To run this app, execute "python app_web.py" in your terminal
    # and then open http://127.0.0.1:5000 in your web browser.
    app.run(debug=True)