import os


line = "Restart required: your 40 tabs will return as login screens. Your unsaved resignation won't. This update changes nothing you can see. [Restart now] [When you pee]"

assert 1 <= len(line) <= 199 and "\n" not in line
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as entry:
    entry.write(line)
print(line)
print(f"Character count: {len(line)}")
