from fastapi import FastAPI, HTTPException, Query
from news_api.schemas import NewsCreate, NewsResponse
from news_api.services import (
    get_all_news, create_news, get_news_by_id, delete_news)
from typing import Optional

app = FastAPI(title="Simple News API Service")


@app.get("/news", response_model=list[NewsResponse])
def list_news(category: Optional[str] = Query(default=None)):
    return get_all_news(category)

@app.post("/news", response_model=NewsResponse)
def add_news(news: NewsCreate):
    return create_news(news.title, news.category)

@app.get("/news/{news_id}", response_model=NewsResponse)
def get_news(news_id: int):
    news = get_news_by_id(news_id)
    if not news:
        raise HTTPException(status_code=404, detail="News not found")
    return news

@app.delete("/news/{news_id}", response_model=NewsResponse)
def remove_news(news_id: int):
    news = delete_news(news_id)
    if not news:
        raise HTTPException(status_code=404, detail="News not found")
    return news
