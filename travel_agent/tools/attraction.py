from .client import fetch_page, fetch_all


def get_attractions(page: int = 1, regions: list[str] | None = None) -> dict:
    """依照行政區查詢桃園觀光景點。"""

    return fetch_page("attraction", page=page, regions=regions)


def get_all_attractions(regions: list[str] | None = None) -> list[dict]:
    """取得指定行政區的所有觀光景點。"""

    return fetch_all("attraction", regions=regions)
