import html
import re

from datetime import datetime, timezone, timedelta

from .client import fetch_page, parse_response

MAX_RESULTS = 8
TAIWAN_TZ = timezone(timedelta(hours=8))


def get_today() -> dict:
    """取得台灣目前的日期。"""
    return {"date": datetime.now(TAIWAN_TZ).date().isoformat()}


def clean_text(value) -> str:
    text = html.unescape(str(value or ""))
    text = re.sub(r"<[^>]+>", " ", text)
    return " ".join(text.split())


def get_classes(record: dict) -> list[str]:

    classes = record.get("Classes") or {}

    values = classes.get("Class") or []

    if isinstance(values, str):
        return [values]

    return values if isinstance(values, list) else []


def simplify_record(record: dict) -> dict:

    result = {
        "id": record.get("Id"),
        "name": clean_text(record.get("Name")),
        "description": clean_text(record.get("Description"))[:400],
        "district": record.get("District"),
        "categories": get_classes(record),
        "address": record.get("Address"),
        "longitude": record.get("East-Longitude"),
        "latitude": record.get("North-Latitude"),
        "open_time": record.get("Open-Time"),
        "ticket": record.get("Ticket"),
        "start": record.get("Start"),
        "end": record.get("End"),
        "posted": record.get("Posted"),
        "stars": record.get("Stars"),
        "website": record.get("TYWebsite"),
    }

    images = record.get("Images") or {}
    images = images.get("Image") or []

    if isinstance(images, dict):
        images = [images]

    if images and isinstance(images[0], dict):
        result["image"] = images[0].get("Src")

    return {
        key: value for key, value in result.items() if value is not None and value != ""
    }


def query_api(
    api_name: str,
    page: int = 1,
    keyword: str = "",
    category: str = "",
    offset: int = 0,
    **filters
) -> dict:

    try:

        if page < 1 or offset < 0:
            raise ValueError("Invalid page or offset")

        data = fetch_page(api_name, page=page, **filters)

        total, records = parse_response(data)

        results = []
        missing_names = 0

        for record in records:

            name = clean_text(record.get("Name"))

            if not name:
                missing_names += 1
                continue

            classes = get_classes(record)

            if category:
                if not any(category.casefold() in c.casefold() for c in classes):
                    continue

            if keyword:

                searchable = " ".join(
                    [
                        name,
                        clean_text(record.get("Description")),
                        clean_text(record.get("Address")),
                        " ".join(classes),
                    ]
                )

                if keyword.casefold() not in searchable.casefold():
                    continue

            results.append(simplify_record(record))

        selected = results[offset : offset + MAX_RESULTS]

        next_offset = offset + MAX_RESULTS

        return {
            "status": "success",
            "source": "桃園市政府觀光旅遊局",
            "api": api_name,
            "page": page,
            "api_total": total,
            "page_records": len(records),
            "matched_on_page": len(results),
            "missing_names_on_page": missing_names,
            "returned": len(selected),
            "next_offset": (next_offset if next_offset < len(results) else None),
            "results": selected,
        }

    except Exception as error:

        return {"status": "error", "api": api_name, "message": str(error)}


def search_attractions(
    district: str = "",
    keyword: str = "",
    category: str = "",
    page: int = 1,
    offset: int = 0,
) -> dict:
    """搜尋桃園景點，可指定中文行政區、關鍵字及本地分類。"""

    return query_api(
        "attraction",
        page=page,
        offset=offset,
        keyword=keyword,
        category=category,
        regions=[district] if district else None,
    )


def search_restaurants(
    district: str = "",
    keyword: str = "",
    category: str = "",
    page: int = 1,
    offset: int = 0,
) -> dict:
    """搜尋桃園美食及商家，例如客家料理、夜市、特色餐廳。"""

    return query_api(
        "consume",
        page=page,
        offset=offset,
        keyword=keyword,
        category=category,
        regions=[district] if district else None,
    )


def search_accommodation(
    district: str = "",
    keyword: str = "",
    category: str = "",
    page: int = 1,
    offset: int = 0,
) -> dict:
    """搜尋桃園住宿，可指定行政區及本地住宿分類。"""

    return query_api(
        "accommodation",
        page=page,
        offset=offset,
        keyword=keyword,
        category=category,
        regions=[district] if district else None,
    )


def search_events(
    year: int = 0, keyword: str = "", page: int = 1, offset: int = 0
) -> dict:
    """搜尋指定年份的桃園觀光活動。年份為0時使用今年。"""

    if year == 0:
        year = datetime.now(TAIWAN_TZ).year

    return query_api("calendar", page=page, offset=offset, keyword=keyword, year=year)


def search_news(
    keyword: str = "",
    category: str = "",
    begin: str = "",
    end: str = "",
    page: int = 1,
    offset: int = 0,
) -> dict:
    """搜尋桃園觀光消息，可指定日期及本地分類。"""

    return query_api(
        "news",
        page=page,
        offset=offset,
        keyword=keyword,
        category=category,
        begin=begin or None,
        end=end or None,
    )


def search_albums(keyword: str = "", page: int = 1, offset: int = 0) -> dict:
    """搜尋桃園觀光相簿及景點照片。"""

    return query_api("album", page=page, offset=offset, keyword=keyword)


AGENT_TOOLS = [
    get_today,
    search_attractions,
    search_restaurants,
    search_accommodation,
    search_events,
    search_news,
    search_albums,
]
