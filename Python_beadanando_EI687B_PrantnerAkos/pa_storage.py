import json, pathlib

DATA_PATH = pathlib.Path("data/series.json")
RATING_PATH = pathlib.Path("data/my_ratings.json")

def pa_ensure_store():
    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    if not DATA_PATH.exists():
        DATA_PATH.write_text("[]", encoding="utf-8")
    if not RATING_PATH.exists():
        RATING_PATH.write_text("{}", encoding="utf-8")

def pa_load_series():
    pa_ensure_store()
    with DATA_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)

def pa_save_series(items):
    pa_ensure_store()
    with DATA_PATH.open("w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False, indent=2)

def pa_load_ratings():
    pa_ensure_store()
    with RATING_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)

def pa_save_ratings(ratings):
    pa_ensure_store()
    with RATING_PATH.open("w", encoding="utf-8") as f:
        json.dump(ratings, f, ensure_ascii=False, indent=2)

CHAR_PATH = pathlib.Path("data/characters.json")

def pa_char_ensure():
    CHAR_PATH.parent.mkdir(parents=True, exist_ok=True)
    if not CHAR_PATH.exists():
        CHAR_PATH.write_text("{}", encoding="utf-8")

def pa_char_load():
    pa_char_ensure()
    with CHAR_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)

def pa_char_save(data):
    pa_char_ensure()
    with CHAR_PATH.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

TOP10_PATH = pathlib.Path("data/top10.json")

def pa_top10_ensure():
    TOP10_PATH.parent.mkdir(parents=True, exist_ok=True)
    if not TOP10_PATH.exists():
        TOP10_PATH.write_text(json.dumps({"series": [None]*10}, ensure_ascii=False, indent=2), encoding="utf-8")

def pa_top10_load():
    pa_top10_ensure()
    with TOP10_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)

def pa_top10_save(data):
    pa_top10_ensure()
    with TOP10_PATH.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


import json, pathlib

TOP10C_PATH = pathlib.Path("data/top10_characters.json")

def pa_top10c_ensure():
    TOP10C_PATH.parent.mkdir(parents=True, exist_ok=True)
    if not TOP10C_PATH.exists():
        empty = {"characters": [{"name": "", "title": "", "role": ""} for _ in range(10)]}
        TOP10C_PATH.write_text(json.dumps(empty, ensure_ascii=False, indent=2), encoding="utf-8")

def pa_top10c_load():
    pa_top10c_ensure()
    with TOP10C_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)

def pa_top10c_save(data):
    pa_top10c_ensure()
    with TOP10C_PATH.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

