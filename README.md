# LectureLab

LectureLab is a Streamlit application that turns a public YouTube lecture into structured study notes using the Gemini API. Paste a YouTube URL, choose the output language and difficulty level, and the app generates a title, summary, chapter breakdown, and key terms.

## Features

- Streamlit-based lecture study interface
- YouTube URL validation for standard, shortened, and Shorts links
- Generated structured notes with:
  - Lecture title
  - Summary
  - Chapters with timestamps and key points
  - Important terms and definitions
- Output language selection: English, Hindi, or Hinglish
- Difficulty selection: Beginner, Intermediate, or Advanced
- Embedded lecture video and study-kit output
- API usage call details are stored in Streamlit session state

> **Current limitation:** the Flashcards, Quiz, and Usage tabs in `app.py` are still placeholders. The sidebar's Flashcard and Quiz question-count controls are currently not connected to note generation.

## Requirements

- Python 3
- A Gemini API key
- Internet access
- A public YouTube lecture that Gemini can read

Python dependencies are listed in `requirements.txt`:

- `streamlit`
- `google-genai`
- `python-dotenv`

## Setup

1. Clone the repository and open it in a terminal.

2. Create and activate a virtual environment:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. Install dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root:

   ```dotenv
   GEMINI_API_KEY=your_api_key_here
   ```

   Do not commit your real API key. `.env` is already excluded by `.gitignore`.

5. Start the app:

   ```powershell
   streamlit run app.py
   ```

6. Open the local URL shown by Streamlit, paste a YouTube lecture URL, select a language and level in the sidebar, and click **Build Study Kit**.

## Supported YouTube URL formats

The URL validator recognizes these formats:

- `https://www.youtube.com/watch?v=VIDEO_ID`
- `https://youtu.be/VIDEO_ID`
- `https://www.youtube.com/shorts/VIDEO_ID`

The extracted video ID must be 11 characters long.

## Configuration

`config.py` contains:

- `MODEL`: the Gemini model used for note extraction
- `LANGUAGES`: available output languages
- `LEVELS`: available explanation levels
- `NOTES_PROMPT`: prompt used for lecture analysis
- `NOTES_SCHEMA`: JSON schema for structured Gemini output

Update these values to change the model or supported options.

## How `app.py` works

1. `app.py` initializes Streamlit and applies the application's page styling.
2. Session defaults are initialized for the YouTube link, generated notes, study content, and API log.
3. The sidebar collects the output language, difficulty level, and placeholder flashcard/quiz counts.
4. The input screen validates the YouTube URL and sends the normalized public video URL to Gemini.
5. Gemini returns structured notes according to `NOTES_SCHEMA`.
6. The results screen embeds the lecture and displays its title and summary. Flashcards, Quiz, and Usage are currently placeholder tabs.
7. **New video** resets the session state and returns to the input screen.

No lecture-specific result is persisted to disk; study data and API usage entries live in the Streamlit session and are reset when the session is cleared or reset.

## Project structure

| File | Purpose |
| --- | --- |
| `app.py` | Streamlit interface and application state |
| `gemini_client.py` | Gemini client initialization and API calls |
| `config.py` | Model, language, level, prompt, and output schema configuration |
| `helpers.py` | YouTube URL parsing and utility functions |
| `requirements.txt` | Python dependencies |

## Troubleshooting

- **API key missing:** confirm `GEMINI_API_KEY` is set in the project-root `.env` file.
- **Invalid YouTube link:** use a supported public YouTube URL with an 11-character video ID.
- **The video cannot be read:** make sure the video is public and accessible, and try again later if the API reports quota or permission errors.
