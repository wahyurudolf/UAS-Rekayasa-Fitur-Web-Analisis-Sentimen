from google_play_scraper import reviews, Sort
from .utils import clean_text, get_sentiment_label

def analyze_google_play_app(app_id, count=100):
    try:
        # 1. Scraping
        result, _ = reviews(
            app_id,
            lang='id',
            country='id',
            sort=Sort.NEWEST,
            count=count
        )

        if not result:
            return None, "Ulasan tidak ditemukan atau ID salah."

        # 2. Processing
        processed_data = []
        stats = {"Positive": 0, "Negative": 0, "Neutral": 0}

        for r in result:
            cleaned = clean_text(r['content'])
            sentiment = get_sentiment_label(cleaned)
            
            stats[sentiment] += 1
            
            processed_data.append({
                "user": r['userName'],
                "score": r['score'],
                "content": r['content'],
                "sentiment": sentiment
            })
            
        return {
            "app_id": app_id,
            "stats": stats,
            "reviews": processed_data
        }, None

    except Exception as e:
        return None, str(e)