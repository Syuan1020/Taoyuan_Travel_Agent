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


import requests

BASE_URL = "https://travel.tycg.gov.tw/open-api/zh-tw"


def get_calendar(year: int, page: int = 1) -> dict:
    """取得桃園指定年份及頁數的觀光行事曆資料。"""

    url = f"{BASE_URL}/Event/Calendar"

    params = {"year": year, "page": page}

    response = requests.get(
        url, params=params, headers={"accept": "application/json"}, timeout=30
    )

    response.raise_for_status()

    return response.json()


def get_all_calendar(year: int) -> list[dict]:
    """取得桃園指定年份的所有觀光活動。"""

    page = 1
    all_data = []
    total = None

    while page <= 100:

        data = get_calendar(year, page)

        infos = data["Infos"]
        records = infos.get("Info") or []

        if total is None:
            total = int(infos["Declaration"]["Total"])
            print(f"總資料筆數：{total}")

        if total == 0:
            return []

        if not records:
            raise RuntimeError("尚未取得全部資料，但本頁沒有資料")

        all_data.extend(records)

        print(
            f"第 {page} 頁："
            f"取得 {len(records)} 筆，"
            f"累積 {len(all_data)}/{total} 筆"
        )

        if len(all_data) == total:
            return all_data

        if len(all_data) > total:
            raise RuntimeError("取得筆數超過 API 宣告的總筆數")

        page += 1

    raise RuntimeError("超過最大分頁限制")
