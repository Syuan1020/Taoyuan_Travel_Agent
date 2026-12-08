from .client import fetch_page, fetch_all


def get_accommodation(
    page: int = 1,
    regions: list[str] | None = None,
    certification: list[str] | None = None,
) -> dict:
    """依照行政區及星級查詢桃園住宿。"""

    return fetch_page(
        "accommodation", page=page, regions=regions, certification=certification
    )


def get_all_accommodation(
    regions: list[str] | None = None, certification: list[str] | None = None
) -> list[dict]:
    """取得符合行政區及星級條件的所有住宿。"""

    return fetch_all("accommodation", regions=regions, certification=certification)
