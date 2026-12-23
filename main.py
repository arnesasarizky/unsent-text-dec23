import os

LINE = (
    "mom i still have your 14-second voicemail where you just say call me back, "
    "i play it in the car sometimes so it sounds like you're still waiting for me."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
