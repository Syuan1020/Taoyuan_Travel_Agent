import requests

BASE_URL = "https://travel.tycg.gov.tw/open-api/zh-tw"


def get_calendar(year: int, page: int = 1) -> dict:
    """取得桃園指定年份及頁數的觀光行事曆資料。"""

    url = f"{BASE_URL}/Event/Calendar"

    params = {"year": year, "page": page}

    headers = {"accept": "application/json"}

    response = requests.get(url, params=params, headers=headers, timeout=30)

    response.raise_for_status()

    return response.json()
