from .client import fetch_page, fetch_all


def get_restaurants(page: int = 1, regions: list[str] | None = None) -> dict:
    """依照行政區查詢桃園美食。"""

    return fetch_page("consume", page=page, regions=regions)


def get_all_restaurants(regions: list[str] | None = None) -> list[dict]:
    """取得指定行政區的所有美食資料。"""

    return fetch_all("consume", regions=regions)
