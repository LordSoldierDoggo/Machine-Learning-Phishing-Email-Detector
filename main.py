from flask import Flask, request, jsonify
import joblib
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Load the trained phishing pipeline
phishing_pipeline = joblib.load('phishing_pipeline.pkl')

@app.route('/predict', methods=['POST'])
def predict():
    email_text = request.json.get('email_text', '')
    if not email_text:
        return jsonify({'error': 'Email text is required!'}), 400

    try:
        # The phishing pipeline already includes vectorization and prediction
        prediction = phishing_pipeline.predict([email_text])
        return jsonify({'prediction': prediction[0]})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)

