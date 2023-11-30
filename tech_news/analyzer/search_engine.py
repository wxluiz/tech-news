from datetime import datetime
from tech_news.database import search_news


# Requisito 7
def search_by_title(title):
    """Seu código deve vir aqui"""
    result = [
        (data["title"], data["url"])
        for data in search_news({"title": {"$regex": title, "$options": "i"}})
    ]

    return result


# Requisito 8
def search_by_date(date):
    """Seu código deve vir aqui"""
    try:
        data_date = datetime.strptime(date, "%Y-%m-%d").strftime("%d/%m/%Y")

    except ValueError:
        raise ValueError("Data inválida")

    news = search_news({"timestamp": data_date})
    result = [(data["title"], data["url"]) for data in news]

    return result


# Requisito 9
def search_by_category(category):
    """Seu código deve vir aqui"""
    result = [
        (data["title"], data["url"])
        for data in search_news(
            {"category": {"$regex": category, "$options": "i"}}
        )
    ]

    return result
