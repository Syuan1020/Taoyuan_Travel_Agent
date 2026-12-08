from .client import fetch_page, fetch_all


def get_calendar(year: int, page: int = 1) -> dict:
    """取得指定年份及頁數的觀光活動。"""
    return fetch_page("calendar", page=page, year=year)


def get_all_calendar(year: int) -> list[dict]:
    """取得指定年份的所有觀光活動。"""
    return fetch_all("calendar", year=year)
