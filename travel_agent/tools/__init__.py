from .calendar import get_all_calendar
from .attraction import get_all_attractions
from .consume import get_all_restaurants
from .news import get_all_news
from .accommodation import get_all_accommodation
from .album import get_all_albums

TRAVEL_TOOLS = [
    get_all_calendar,
    get_all_attractions,
    get_all_restaurants,
    get_all_news,
    get_all_accommodation,
    get_all_albums,
]
