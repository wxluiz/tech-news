import requests
import time
from parsel import Selector
from tech_news.database import create_news


# Requisito 1
def fetch(url):
    """Seu código deve vir aqui"""
    time.sleep(1)

    try:
        response = requests.get(
            url, headers={"user-agent": "Fake user-agent"}, timeout=3
        )

        if response.status_code == 200:
            return response.text
        else:
            return None
    except requests.Timeout:
        return None


# Requisito 2
def scrape_updates(html_content):
    """Seu código deve vir aqui"""
    result = []

    selector = Selector(html_content)
    updates = selector.css(".cs-overlay-link::attr(href)").getall()

    result.extend(updates)

    return result


# Requisito 3
def scrape_next_page_link(html_content):
    """Seu código deve vir aqui"""
    selector = Selector(text=html_content)
    next_page = selector.css(".next::attr(href)").get()

    if next_page:
        return next_page

    else:
        return None


# Requisito 4
def scrape_news(html_content):
    """Seu código deve vir aqui"""
    selector = Selector(html_content)

    result = {
        "url": selector.css("link[rel=canonical]::attr(href)").get(),
        "title": selector.css("h1.entry-title::text").get().strip(),
        "timestamp": selector.css("li.meta-date::text").get(),
        "writer": selector.css("span.author a::text").get().strip(),
        "reading_time": int(
            selector.css(".meta-reading-time ::text").get()[:2]
        ),
        "summary": "".join(
            selector.css(
                "div.entry-content > p:first-of-type *::text"
            ).getall()
        ).strip(),
        "category": selector.css("span.label::text").get(),
    }
    return result


# Requisito 5
def get_tech_news(amount):
    """Seu código deve vir aqui"""
    raise NotImplementedError
