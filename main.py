import os

ENTRY = "Dave, I found the hotel receipt in your jeans: 2 a.m. checkout, $180, and you told your wife you were at Greg's. I rinsed it twice. I kept it anyway. It's in the drum with the other 46. The dryer already told the dishwasher."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
