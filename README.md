# 🩺 AI Health Symptom Checker

A web application with a clean, modern interface that uses Google's Generative AI to provide potential health conditions based on user-described symptoms.

## ⚠️ Medical Disclaimer

This tool is for informational purposes only and is **not a substitute for professional medical advice, diagnosis, or treatment**. The information provided by the AI is not guaranteed to be accurate. Always seek the advice of a qualified healthcare provider with any questions you may have regarding a medical condition.

## ✨ Features

-   Clean and responsive web interface built with Flask.
-   Analyzes symptoms using the Google Generative AI API.
-   Provides a list of potential conditions with brief descriptions.
-   Securely manages API keys using environment variables.

## 🛠️ Tech Stack

-   **Backend:** Python
-   **Web Framework:** Flask
-   **Frontend:** HTML, CSS
-   **API:** Google Generative AI

## ⚙️ Setup and Installation

1.  **Clone the repository or download the files.**
2.  **Install the required dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Create your secret key file:**
    -   Find the `.env.example` file and rename it to `.env`.
    -   Open the `.env` file and add your Google AI API Key:
        ```
        GOOGLE_API_KEY="YOUR_API_KEY_HERE"
        ```

## 🚀 How to Run

1.  Execute the main web application script in your terminal:
    ```bash
    python app_web.py
    ```
2.  Open your web browser and go to the following address:
    **`http://127.0.0.1:5000`**

You can now use the web interface to interact with the bot. To stop the server, go to your terminal and press `Ctrl+C`.