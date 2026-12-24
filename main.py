import os

ENTRY = (
    "Darto, at 2:47 the ice-maker blackmailed me: your last 3 "
    "pickled-plum onigiri, or microwave gossip."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 100, "entry must be 1-100 characters"
    assert len(ENTRY.split()) <= 15, "entry must be at most 15 words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
