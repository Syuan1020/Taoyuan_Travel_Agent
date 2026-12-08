from .client import fetch_page, fetch_all


def get_news(page: int = 1, begin: str | None = None, end: str | None = None) -> dict:
    """依照日期範圍查詢桃園觀光消息。"""

    return fetch_page("news", page=page, begin=begin, end=end)


def get_all_news(begin: str | None = None, end: str | None = None) -> list[dict]:
    """取得指定日期範圍的所有觀光消息。"""

    return fetch_all("news", begin=begin, end=end)
