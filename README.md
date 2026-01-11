# Quotify - AI Quote Generator 🔮

Quotify is a modern, aesthetic web application that uses AI to generate quotes and captions based on your mood or vibe. Built with Flask and powered by the Groq API (Llama 3).

## Features ✨

*   **AI-Powered Generation**: Instantly generates unique quotes using advanced LLMs.
*   **Modern UI**: Beautiful glassmorphism design with animated backgrounds.
*   **Responsive**: Fully responsive interface for mobile and desktop.
*   **Copy to Clipboard**: One-click copying of generated quotes.
*   **Mood-Based**: tailored results based on user input.

## Tech Stack 🛠️

*   **Backend**: Python, Flask
*   **AI Engine**: Groq API (Llama-3.1-8b-instant)
*   **Frontend**: HTML5, CSS3 (Glassmorphism), Vanilla JavaScript
*   **Styling**: Google Fonts (Outfit, Playfair Display)

## Setup & Installation ⚙️

1.  **Clone the repository** (or download source):
    ```bash
    git clone https://github.com/yourusername/quotify.git
    cd quotify
    ```

2.  **Create a virtual environment**:
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # Mac/Linux
    source venv/bin/activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install flask requests python-dotenv
    ```

4.  **Configure Environment**:
    Create a `.env` file in the root directory and add your Groq API key:
    ```env
    GROQ_API_KEY=your_groq_api_key_here
    ```

## Usage 🚀

1.  Run the application:
    ```bash
    python app.py
    ```

2.  Open your browser to:
    `http://127.0.0.1:5000`

3.  Enter a mood (e.g., "Savage", "Dreamy", "Monday Morning") and hit **Generate**.

## License 📄

MIT License
