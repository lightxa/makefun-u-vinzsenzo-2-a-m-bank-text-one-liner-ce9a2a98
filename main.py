import os

ENTRY = (
    "ALERT: $214.99 for a taxidermy pigeon in a top hat, 2:11 AM. "
    "Balance: $3.12, rent due at 9. "
    "He's the financially responsible one in this house now."
)


def main():
    assert 1 <= len(ENTRY) <= 179, len(ENTRY)
    assert ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
