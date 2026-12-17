"""Write a houseplant complaint text message to /output/entry.txt."""

import os

TEXT = "Per my last photosynthesis: it's been a week without water, I'm officially crispy, and the cactus is now my emergency contact."

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")

if __name__ == "__main__":
    main()
