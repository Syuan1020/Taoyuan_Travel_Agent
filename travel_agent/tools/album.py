from .client import fetch_page, fetch_all


def get_albums(page: int = 1) -> dict:
    """取得指定頁數的桃園觀光相簿。"""
    return fetch_page("album", page=page)


def get_all_albums() -> list[dict]:
    """取得所有桃園觀光相簿。"""
    return fetch_all("album")
