"""Write the entry line to /output/entry.txt.

One grandma text: an engagement, a church group, and soup on Sunday.
"""
import os

# 116 characters, one line, soup included.

LINE = "Your cousin got engaged, dear. No pressure — I only told my church group you're 'focusing on yourself.' Soup Sunday?"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
