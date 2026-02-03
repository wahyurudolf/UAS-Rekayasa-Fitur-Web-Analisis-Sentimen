import re
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from textblob import TextBlob
from urllib.parse import urlparse, parse_qs

def extract_app_id(input_str):
    """Mengekstrak ID dari URL lengkap atau mengembalikan input jika sudah ID"""
    if "play.google.com" in input_str:
        try:
            parsed_url = urlparse(input_str)
            query_params = parse_qs(parsed_url.query)
            return query_params.get('id', [None])[0]
        except:
            return None
    return input_str

def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"http\S+|www\S+|https\S+", '', text)
    text = re.sub(r"[^a-z\s]", '', text)
    
    try:
        tokens = word_tokenize(text)
    except LookupError:
        tokens = text.split()
    
    indo_stopwords = stopwords.words('indonesian')
    tokens = [word for word in tokens if word not in indo_stopwords]
    return ' '.join(tokens)

def get_sentiment_label(text):
    polarity = TextBlob(text).sentiment.polarity
    if polarity > 0: return "Positive"
    elif polarity < 0: return "Negative"
    else: return "Neutral"