import os

LINE = "I reset the router at 2 a.m. and set the password to 'neverforget2026' — by 2:03, I'd already forgotten it."

assert 1 <= len(LINE) <= 140, f"entry must be 1-140 chars, got {len(LINE)}"

def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    path = os.path.join(target, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)

if __name__ == "__main__":
    main()
