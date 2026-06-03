# Gemini Chat - A ChatGPT-like Interface for Google Gemini

A simple, clean chat interface built with Python and Streamlit that lets you interact with Google's Gemini LLM models.

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.31+-red.svg)

## Features

- **ChatGPT-like Interface** - Clean, modern chat UI with message history
- **Model Selection** - Choose from multiple Gemini models (Gemini 2.5 Flash, 2.5 Pro, 2.0 Flash, 1.5 Pro, etc.)
- **Adjustable Parameters** - Control temperature and max output tokens
- **Persistent Chat History** - Maintains conversation context within the session
- **Dark Theme** - Easy on the eyes, similar to ChatGPT

## Prerequisites

- Python 3.9 or higher
- A Google Gemini API Key (get one free at [Google AI Studio](https://aistudio.google.com/apikey))

## Setup

1. **Clone or navigate to this directory**

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your API key (optional - can also enter in the UI):**
   
   Create a `.env` file:
   ```
   GOOGLE_API_KEY=your_actual_api_key_here
   ```

4. **Run the app:**
   ```bash
   streamlit run app.py
   ```

   The app will open in your browser at `http://localhost:8501`

## Usage

1. Enter your Google API Key in the sidebar (or set it in `.env`)
2. Select a Gemini model from the dropdown
3. Adjust temperature and max tokens as desired
4. Type your message and press Enter
5. View the AI response in the chat window

## Available Models

| Model | Description |
|-------|-------------|
| gemini-2.5-flash | Latest fast model with great performance |
| gemini-2.5-pro | Most capable model for complex tasks |
| gemini-2.0-flash | Fast and efficient for everyday tasks |
| gemini-2.0-flash-lite | Lightweight, fastest response times |
| gemini-1.5-flash | Previous gen fast model |
| gemini-1.5-pro | Previous gen pro model |

## Project Structure

```
Sample_API_Calling/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── .env.example        # Example environment file
└── README.md           # This file
```

## Troubleshooting

- **"Please enter your Google API Key"** - Add your key in the sidebar or `.env` file
- **Model errors** - Ensure your API key has access to the selected model
- **Import errors** - Run `pip install -r requirements.txt` again
