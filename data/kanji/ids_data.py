import re 

def read_txt(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return [line.rstrip("\n") for line in f if not line.startswith('#')]

def write_txt(file_path, data):
    with open(file_path, "w", encoding="utf-8") as f:
        f.write("\n".join(data))

ids_raw = read_txt("IDS.TXT")
ids_dict = {}
for line in ids_raw:
    cols = line.split("\t")
    # print(len(cols))
    if (len(cols) < 3): continue
    ids_dict[cols[1]] = cols[2:]

def ids_strip(string):
    match = re.search(r"\^(.*?)\$", string)
    if match:
        return match.group(1)
    else:
        return ""

kanji = read_txt("parts.txt")
result = []
for line in kanji:
    kj = line[0]
    if (kj in ids_dict):
        result.append(f"{kj} {" | ".join([ids_strip(comp) for comp in ids_dict[kj] if "J" in comp])}")

write_txt("ids_parts.txt", result)

