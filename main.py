import os

LINE = "★★★★☆ Floor-level service: every midnight fridge raid, he trips over my squeaky hedgehog and pays me in cold cheese rinds from last Tuesday."


def main():
    assert 1 <= len(LINE) <= 199
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
