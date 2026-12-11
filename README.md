# AI Content Generator

## Project Overview
AI Content Generator is a Python-based application that uses Google Gemini AI to generate different types of content based on user input.

Users can enter a topic, select a content type, and choose a writing tone to generate AI-powered content.

## Features
- Generate Instagram Captions
- Generate Facebook Posts
- Generate Blogs
- Generate Emails
- Reusable Prompt Templates
- Few-Shot Examples
- JSON Structured Output
- Loading Spinner
- Error Handling

## Technologies Used
- Python
- Streamlit
- Google Gemini API
- Python-dotenv

## Installation

1. Clone or download this repository.
2. Install the required packages:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the project folder.
4. Add your Gemini API key:

```text
GEMINI_API_KEY=your_api_key_here
```

5. Run the application:

```bash
streamlit run app.py
```

## Project Structure

- `app.py` – Main application
- `requirements.txt` – Required Python packages
- `.env` – API key configuration

## Author
Aansa Fahim