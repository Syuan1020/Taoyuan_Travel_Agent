REGIONS = {
    "桃園區": "taoyuan",
    "中壢區": "zhongli",
    "平鎮區": "pingzhen",
    "八德區": "bade",
    "楊梅區": "yangmei",
    "大溪區": "daxi",
    "蘆竹區": "luzhu",
    "大園區": "dayuan",
    "龜山區": "guishan",
    "新屋區": "xinwu",
    "觀音區": "guanyin",
    "復興區": "fuxing",
    "龍潭區": "longtan",
}


API_PARAMS = {
    "calendar": {"year", "page"},
    "attraction": {"page", "regions"},
    "consume": {"page", "regions"},
    "news": {"page", "begin", "end"},
    "accommodation": {"page", "regions", "certification"},
    "album": {"page"},
}


ARRAY_PARAMS = {"regions", "certification"}

# 多選參數的序列化方式，暫定 CSV
ARRAY_FORMAT = "csv"
