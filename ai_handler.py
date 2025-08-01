import google.generativeai as genai
from config import API_KEY, MODEL_NAME

def configure_ai_model():
    """Configures the generative AI model with the API key."""
    if not API_KEY:
        raise ValueError("API key not found. Please set the GOOGLE_API_KEY in your .env file.")
    genai.configure(api_key=API_KEY)

def get_symptom_analysis(symptoms: str) -> str:
    """Sends symptoms to the AI model and gets an analysis."""
    try:
        model = genai.GenerativeModel(MODEL_NAME)
        prompt = f"""
        Analyze the following symptoms and provide a list of possible related health conditions.
        For each condition, provide a brief, easy-to-understand description.

        IMPORTANT: Start your entire response with a clear, bolded disclaimer:
        '**Disclaimer: This is not a medical diagnosis. Please consult a healthcare professional for accurate advice.**'

        The user's symptoms are: "{symptoms}"

        Format the output clearly and make it readable.
        """
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"An error occurred while communicating with the AI model: {e}"