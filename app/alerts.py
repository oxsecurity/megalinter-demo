import logging

LOGGER = logging.getLogger("weather.alerts")


def send_alert(city: str, level: str) -> str:
    # Notify the on-call team when we receive a storm warning
    message = f"Storm alert for {city}: level {level}"
    LOGGER.warning(message)
    return message
