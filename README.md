# Sentiment Analysis Tool

This project connects a web frontend (b.html) with a Python Flask backend for sentiment analysis.

## Setup Instructions

### 1. Install Python Dependencies

Open a terminal in the project directory and run:

```bash
pip install -r requirements.txt
```

### 2. Download TextBlob Corpora

After installing the requirements, download the necessary TextBlob data:

```bash
python -m textblob.download_corpora
```

### 3. Start the Flask Backend

Run the Flask server:

```bash
python app.py
```

The server will start on `http://127.0.0.1:5000`

### 4. Open the Frontend

Open `b.html` in your web browser. The frontend is already configured to connect to the Flask backend at `http://127.0.0.1:5000/analyze`.

## Usage

1. Make sure the Flask backend is running
2. Open b.html in your browser
3. Enter text in the input field
4. Click "Analyze" button
5. View the sentiment analysis results

## Features

- Real-time sentiment analysis
- Support for text input
- Displays sentiment (Positive/Negative/Neutral) and polarity score
- Clean, modern UI with dark/light theme toggle

## API Endpoint

### POST /analyze

Request body:
```json
{
  "text": "Your text here"
}
```

Response:
```json
{
  "sentiment": "Positive",
  "polarity": 0.5
}
```

## Notes

- The backend uses TextBlob for sentiment analysis
- CORS is enabled to allow the frontend to communicate with the backend
- The polarity score ranges from -1 (most negative) to 1 (most positive)
