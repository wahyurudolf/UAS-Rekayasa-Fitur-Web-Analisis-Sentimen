from flask import Flask
import nltk

def create_app():
    app = Flask(__name__)
    app.config.from_object('config.Config')

    # Setup NLTK Data (Download jika belum ada)
    try:
        nltk.data.find('tokenizers/punkt')
    except LookupError:
        print("Downloading NLTK data...")
        nltk.download('punkt')
        nltk.download('stopwords')
        nltk.download('punkt_tab')

    # Register Blueprint/Routes
    from .routes import main
    app.register_blueprint(main)

    return app