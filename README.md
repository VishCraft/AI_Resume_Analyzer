# AI Resume Analyzer

A modern web app to analyze resumes using AI, built with Flask and Python. Upload your resume (PDF or DOCX), and get instant feedback and analysis.

<img width="2940" height="1290" alt="image" src="https://github.com/user-attachments/assets/f23e95b2-4e75-42cb-be6c-a0f35adf3066" />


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

4. **Create a `.env` file and add your OpenAI API key:**

   - Go to [OpenAI API Keys](https://platform.openai.com/account/api-keys) and log in or sign up.
   - Click "Create new secret key" and copy your API key (starts with `sk-`).
   - In the project root, create a file named `.env` and add this line:

     ```env
     OPENAI_API_KEY=sk-...your-key-here...
     ```

   - **Do not share your API key or commit `.env` to git.**

5. **Run the app:**

   ```bash
   python app.py
   ```

   The app will be available at [http://127.0.0.1:5000](http://127.0.0.1:5000)

## Notes

- You need an OpenAI API key with sufficient quota to use the AI features.
- Only PDF and DOCX files are accepted for upload.
- For production, use a WSGI server (e.g., gunicorn) instead of Flask's built-in server.
- The `.env` file is ignored by git for security.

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
