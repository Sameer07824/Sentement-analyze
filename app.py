from flask import Flask, request, jsonify # pyright: ignore[reportMissingImports]
from textblob import TextBlob # pyright: ignore[reportMissingImports]
from flask_cors import CORS   # pyright: ignore[reportMissingModuleSource] # to allow requests from your frontend

app = Flask(__name__)
CORS(app)  # enables cross-origin requests

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.get_json()
    text = data.get('text', '')

    if not text.strip():
        return jsonify({'error': 'No text provided'}), 400

    # Simple sentiment polarity: -1 (negative) to +1 (positive)
    polarity = TextBlob(text).sentiment.polarity

    if polarity > 0.1:
        sentiment = 'positive'
    elif polarity < -0.1:
        sentiment = 'negative'
    else:
        sentiment = 'neutral'

    return jsonify({
        'sentiment': sentiment,
        'polarity': polarity
    })

if __name__ == '__main__':
    app.run(debug=True)

fetch('http://localhost:5000/api/data')
  .then(res => res.json())
  .then(data => console.log(data));
