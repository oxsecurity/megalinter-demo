import json
from pathlib import Path

CONFIG_FILE = Path(__file__).parent.parent / "config" / "settings.json"


def load_settings() -> dict:
    with CONFIG_FILE.open(encoding="utf-8") as config_file:
        return json.load(config_file)


def forecast(city: str) -> str:
    settings = load_settings()
    return f"{settings['greeting']} The weather in {city} is sunny."


if __name__ == "__main__":
    print(forecast("Paris"))
