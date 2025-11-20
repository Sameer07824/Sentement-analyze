from flask import Flask, jsonify, request
from flask_cors import CORS
from transformers import pipeline
from nltk.sentiment import SentimentIntensityAnalyzer
import nltk

# Download NLTK data
try:
    nltk.data.find('vader_lexicon')
except LookupError:
    nltk.download('vader_lexicon')

app = Flask(__name__)
CORS(app)

# Initialize models
sia = SentimentIntensityAnalyzer()
model_path = r"C:\Users\mkpav\OneDrive\Desktop\sentiment"
sent_pipeline = pipeline("sentiment-analysis", model=model_path, tokenizer=model_path)

@app.route('/api/analyze', methods=['POST'])
def analyze_sentiment():
    data = request.get_json()
    text = data.get('text', '')
    
    if not text:
        return jsonify({'error': 'No text provided'}), 400
    
    # VADER analysis
    vader_scores = sia.polarity_scores(text)
    
    # RoBERTa analysis
    roberta_result = sent_pipeline(text)[0]
    
    return jsonify({
        'text': text,
        'vader': vader_scores,
        'roberta': {
            'label': roberta_result['label'],
            'score': roberta_result['score']
        }
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
