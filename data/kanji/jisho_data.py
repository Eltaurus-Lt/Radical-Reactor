import json
from bs4 import BeautifulSoup as bs
import requests

def split_and_strip(string):
    return [s.strip() for s in string.split(",") if s.strip()]

def read_txt(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return [line.rstrip("\n") for line in f]

def write_txt(file_path, data):
    with open(file_path, "w", encoding="utf-8") as f:
        f.write("\n".join(data))

def read_json(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)

def write_json(file_path, data):
    indent = 4
    if isinstance(data, dict):
        items = [
            " " * indent + json.dumps(k, ensure_ascii=False) + ": " +
            json.dumps(v, ensure_ascii=False)
            for k, v in data.items()
        ]
        text_data = f"{{\n{",\n".join(items)}\n}}"

    if isinstance(data, list):
        items = [
            " " * indent + json.dumps(v, ensure_ascii=False)
            for v in data
        ]
        text_data = f"[\n{",\n".join(items)}\n]"

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(text_data)

def fetch_html(url):
    try:
        response = requests.get(url, timeout = 10)
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"{e}\n")
        return None

def jisho_data(kanji):
    html = fetch_html(f"https://jisho.org/search/{kanji}%20%23kanji")
    soup = bs(html, "html.parser")  
    
    parts = None
    for div in soup.select(".radicals"):
        if "Parts:" in div.get_text():
            dd = div.find("dd")
            if dd:
                if parts:
                    print(f"double results: {kanji}\n")
                else:
                    parts = dd.get_text(strip=True)
            else:
                print(f"dd error: {kanji}\n")

    meanings = soup.select_one(".kanji-details__main-meanings").get_text(strip=True)

    return parts, split_and_strip(meanings)

raw = read_json("kanji0.json")["ids"]
result_list = []

count = 0
for dictlet in raw:
    count += 1
    # if count > 5: break

    print(f"\r{count}({dictlet["id"]}): {dictlet["character"]}", end="", flush=True)

    parts, meanings = jisho_data(dictlet["character"])

    result_list.append({
        "kanji": dictlet["character"],
        "jisho": {
            "meanings": meanings,
            "parts": parts
        },
        "rtk": {
            "n": dictlet["id"]
        }
    })

write_json("kanji.json", result_list)

