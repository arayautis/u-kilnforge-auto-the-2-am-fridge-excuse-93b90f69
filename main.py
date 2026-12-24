import os

ENTRY = (
    "Darto, at 2:47 my ice-maker demanded your last 3 pickled-plum "
    "onigiri, threatening microwave gossip."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
