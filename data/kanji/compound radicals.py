def read_txt(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return [line.rstrip("\n") for line in f]

def write_txt(file_path, data):
    with open(file_path, "w", encoding="utf-8") as f:
        f.write("\n".join(data))

lines = read_txt("parts.txt")
exclusions = "?？jτ|｜〾⿱⿰⿳⿲⿴⿹⿺⿸⿵⿷⿻"
subs_dict = {}
kanji = set()
for line in lines:
    kanji.add(line[0])
    subs = set(line[2:])
    for sub in subs:
        if sub in exclusions:
            continue
        if sub in subs_dict:
            subs_dict[sub] += 1
        else:
            subs_dict[sub] = 1

write_txt("subs_count.txt", [f"{subs_dict[sub]}{sub}" for sub in subs_dict if sub not in kanji and subs_dict[sub] > 5])
