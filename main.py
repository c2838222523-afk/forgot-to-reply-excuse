import os

LINE = "I answered you so thoroughly in my head that my brain marked the thread 'done' and promoted your actual text to a notification I now fear opening."

assert "\n" not in LINE and len(LINE) <= 200, len(LINE)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
