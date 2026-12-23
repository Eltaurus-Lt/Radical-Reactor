import json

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

def unwrap(json_filename, property):
    json_data = read_json(json_filename)
    write_txt(f"{property}.txt", [f"{item["kanji"]} {item["jisho"][property]}" for item in json_data])

unwrap("kanji.json", "parts")