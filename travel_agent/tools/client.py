import json
import logging

from pathlib import Path
from urllib.parse import urlsplit, parse_qsl

import requests

from .constants import API_PARAMS, ARRAY_PARAMS, ARRAY_FORMAT, REGIONS

CONFIG_PATH = Path(__file__).with_name("api_urls.json")

TIMEOUT = 30
MAX_PAGES = 1000

logger = logging.getLogger(__name__)


def get_api_config(api_name: str):

    with CONFIG_PATH.open("r", encoding="utf-8") as f:
        config = json.load(f)

    raw_url = config.get(api_name)

    if not raw_url:
        raise ValueError(f"Unknown API: {api_name}")

    parts = urlsplit(raw_url)

    if (
        parts.scheme != "https"
        or parts.netloc != "travel.tycg.gov.tw"
        or not parts.path.startswith("/open-api/")
    ):
        raise ValueError("Invalid API URL")

    url = f"{parts.scheme}://" f"{parts.netloc}{parts.path}"

    params = dict(parse_qsl(parts.query, keep_blank_values=True))

    return url, params


def normalize_param(key, value):

    if key == "regions":

        values = value if isinstance(value, list) else [value]

        value = [REGIONS.get(item, item) for item in values]

        if any(item not in REGIONS.values() for item in value):
            raise ValueError("Invalid region")

    if key in ARRAY_PARAMS:

        values = value if isinstance(value, list) else [value]

        if ARRAY_FORMAT == "csv":
            return ",".join(values)

        if ARRAY_FORMAT == "multi":
            return values

        raise ValueError("Invalid array format")

    return value


def fetch_page(api_name: str, page: int = 1, **filters) -> dict:

    if page < 1:
        raise ValueError("Invalid page")

    if api_name not in API_PARAMS:
        raise ValueError("Unknown API")

    url, params = get_api_config(api_name)

    params["page"] = page

    for key, value in filters.items():

        if key not in API_PARAMS[api_name]:
            raise ValueError(f"{api_name} does not support {key}")

        if value is None:
            continue

        params[key] = normalize_param(key, value)

    response = requests.get(
        url, params=params, headers={"accept": "application/json"}, timeout=TIMEOUT
    )

    response.raise_for_status()

    if response.status_code == 204:
        return {"Infos": {"Declaration": {"Total": "0"}, "Info": []}}

    data = response.json()

    if not isinstance(data, dict):
        raise ValueError("Invalid JSON response")

    return data


def parse_response(data: dict) -> tuple[int, list[dict]]:

    infos = data["Infos"]

    total = int(infos["Declaration"]["Total"])

    records = infos.get("Info") or []

    if isinstance(records, dict):
        records = [records]

    if not isinstance(records, list):
        raise ValueError("Invalid Info format")

    if any(not isinstance(item, dict) for item in records):
        raise ValueError("Invalid record")

    if total < 0:
        raise ValueError("Invalid total")

    return total, records


def fetch_all(api_name: str, **filters) -> list[dict]:

    if "page" in filters:
        raise ValueError("fetch_all controls page automatically")

    all_data = []
    expected_total = None

    seen_pages = set()
    seen_ids = set()

    for page in range(1, MAX_PAGES + 1):

        data = fetch_page(api_name, page=page, **filters)

        total, records = parse_response(data)

        if expected_total is None:
            expected_total = total

        if total != expected_total:
            raise RuntimeError("API total changed during pagination")

        if total == 0 and not records:
            return []

        if not records:
            raise RuntimeError("Incomplete pagination")

        signature = json.dumps(records, sort_keys=True, ensure_ascii=False)

        if signature in seen_pages:
            raise RuntimeError("Duplicate page detected")

        seen_pages.add(signature)

        for record in records:

            record_id = record.get("Id")

            if record_id is not None:

                record_id = str(record_id)

                if record_id in seen_ids:
                    raise RuntimeError(f"Duplicate ID: {record_id}")

                seen_ids.add(record_id)

            all_data.append(record)

        logger.info(
            "[%s] Page %d: %d/%d", api_name, page, len(all_data), expected_total
        )

        if len(all_data) == expected_total:
            return all_data

        if len(all_data) > expected_total:
            raise RuntimeError("Record count exceeds total")

    raise RuntimeError("Maximum page limit exceeded")
