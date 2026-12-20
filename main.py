from pathlib import Path


def apology_tax_text() -> str:
    door = Path("/output/entry.txt")
    text = "u said back in 5 at 6:10. i counted 47 dog years, forgave u at year 12, still at the door. bring chicken nuggets as apology tax."
    door.parent.mkdir(parents=True, exist_ok=True)
    door.write_text(text + "\n", encoding="utf-8")
    return text


if __name__ == "__main__":
    sent = apology_tax_text()
    print(sent)
    print(len(sent))
