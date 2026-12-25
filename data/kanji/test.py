def read_txt(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return [line.rstrip("\n") for line in f]

count = 0
unprocessed = "？?个犯尚杰刈汁込買滴初乞艾并忙扎廾爪化礼老阡乙"
kj = read_txt("parts.txt")
for kanji in kj:
    parts = kanji.split(" ")[1]
    processed = True
    for part in parts:
        if part in unprocessed:
            print(f"{parts} {part}")
            processed = False
            break
    if not processed:
        count += 1

print(count)