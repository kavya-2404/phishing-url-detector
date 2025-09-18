# src/feature_extraction.py
from urllib.parse import urlparse
import math, re

SUSPICIOUS = ['login','secure','account','update','verify','bank','confirm','signin','webscr','reset']

def extract_features(url):
    if not url.startswith(('http://','https://')):
        url = 'http://' + url
    parsed = urlparse(url)
    full = url
    hostname = parsed.netloc or ''

    features = {}
    features['url_length'] = len(full)
    features['hostname_length'] = len(hostname)
    features['count_digits'] = sum(c.isdigit() for c in full)
    features['count_letters'] = sum(c.isalpha() for c in full)
    features['count_special'] = sum(not c.isalnum() for c in full)
    features['num_dots'] = hostname.count('.')
    features['has_ip'] = 1 if re.match(r'^\d+\.\d+\.\d+\.\d+$', hostname) else 0
    features['has_https'] = 1 if full.startswith('https') else 0
    features['suspicious_word'] = 1 if any(w in full.lower() for w in SUSPICIOUS) else 0

    if len(full) > 0:
        probs = [full.count(c)/len(full) for c in set(full)]
        features['entropy'] = -sum(p * math.log2(p) for p in probs)
    else:
        features['entropy'] = 0.0

    return features
