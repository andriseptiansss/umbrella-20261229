import os

ENTRY = (
    "Sorry I flipped, but you only ever opened me for drizzle and once to "
    "kill a spider, so when that bus-stop gust hit I figured we were "
    "finally taking the shower you'd promised me since Tuesday."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(ENTRY)
print(len(ENTRY))
