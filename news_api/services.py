from news_api.db import news_db
from news_api.models import News
from typing import Optional

def get_all_news(category: Optional[str] = None):
    if category:
        return [n for n in news_db if n.category.lower() == category.lower()]
    return news_db

def create_news(title: str, category: str):
    news_id = len(news_db) + 1
    news = News(news_id, title, category)
    news_db.append(news)
    return news

from typing import Optional

def get_news_by_id(news_id: int):
    for news in news_db:
        if news.id == news_id:
            return news
    return None


def delete_news(news_id: int):
    for index, news in enumerate(news_db):
        if news.id == news_id:
            return news_db.pop(index)
    return None
