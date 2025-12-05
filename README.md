# AI Resume Analyzer

A modern web app to analyze resumes using AI, built with Flask and Python. Upload your resume (PDF or DOCX), and get instant feedback and analysis.

## Features

- Upload resume (**PDF, DOCX only**)
- AI-powered resume analysis (OpenAI API required)
- Clean, modern UI with glassmorphism and light/dark themes
- Delete and re-upload resume functionality
- Responsive design

## Setup

1. **Clone the repository:**

   ```bash
   git clone <your-repo-url>
   cd resume_analyzer_ai
   ```

2. **Create a virtual environment:**

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**

   - Create a `.env` file in the project root:
     ```env
     OPENAI_API_KEY=your_openai_api_key_here
     ```

5. **Run the app:**
   ```bash
   python app.py
   ```
   The app will be available at [http://127.0.0.1:5000](http://127.0.0.1:5000)

## Notes

- You need an OpenAI API key with sufficient quota to use the AI features.
- Only PDF and DOCX files are accepted for upload.
- For production, use a WSGI server (e.g., gunicorn) instead of Flask's built-in server.

## Project Structure

```
resume_analyzer_ai/
├── app.py
├── requirements.txt
├── .env
├── analyzers/
│   ├── __init__.py
│   ├── file_parser.py
│   ├── openai_client.py
│   ├── resume_nlp.py
│   └── scoring.py
├── static/
│   └── styles.css
├── templates/
│   ├── index.html
│   └── result.html
├── uploads/
└── README.md
```

## License

MIT
