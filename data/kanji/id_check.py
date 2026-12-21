import json
with open("kanji0.json", "r", encoding="utf-8") as file:
    data = json.load(file)

no_ids = data["no_ids"]
ids = data["no_ids"]

# print(f"{len(no_ids)} | {len(ids)}")

counter_in = 0
counter_no = 0
for kanji in no_ids:
    if kanji in ids:
        counter_in += 1
    else:
        counter_no += 1

print(f"{counter_in} | {counter_no}")

for kanji in ids:
    if kanji in no_ids:
        counter_in += 1
    else:
        counter_no += 1

print(f"{counter_in} | {counter_no}")