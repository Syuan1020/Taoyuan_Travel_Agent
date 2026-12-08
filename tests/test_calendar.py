import json

from travel_agent.tools.calendar import get_calendar


def main():
    data = get_calendar(year=2026, page=1)

    print(json.dumps(data, ensure_ascii=False, indent=4))


if __name__ == "__main__":
    main()
