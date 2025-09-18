# Phishing URL Detector

Simple ML project that classifies URLs as `phishing` or `legitimate` using lexical features.

## Quickstart (local)
1. Create & activate venv:
   - Windows: `python -m venv venv` then `venv\Scripts\activate`
   - Mac/Linux: `python -m venv venv` then `source venv/bin/activate`

2. Install dependencies:
pip install -r requirements.txt

3. Train model:
python src/train_model.py

4. Run API:
python src/app.py

5. Predict example:
curl -X POST -H "Content-Type: application/json" -d "{\"url\":\"http://paypal.verify-login.example.org\"}" http://127.0.0.1:5000/predict
