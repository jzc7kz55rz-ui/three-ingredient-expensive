"""Serve one three-ingredient recipe that tastes expensive."""

from pathlib import Path

RECIPE = "Blister cherry tomatoes in brown butter, spoon over torn mozzarella, and wait 60 seconds before eating — cheap ingredients, expensive silence."
LIMIT = 160


def checked_recipe():
    text = RECIPE.strip()
    if not 1 <= len(text) <= LIMIT:
        raise ValueError("recipe must fit the gate")
    return text


def serve():
    plate = Path("/output/entry.txt")
    try:
        plate.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        plate = Path("entry.txt")
    plate.write_text(checked_recipe(), encoding="utf-8")


if __name__ == "__main__":
    serve()
