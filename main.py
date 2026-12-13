import os

LINE = (
    "Being human started as a free trial that auto-renews daily, payable in "
    "back pain, password resets, and knees that announce every staircase: ★★☆☆☆"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
