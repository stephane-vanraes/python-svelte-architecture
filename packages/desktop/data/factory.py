# packages/desktop/data/factory.py
from app_core import SummaryRepository
from colorama import Fore

_COLOURS = {
    "red": Fore.RED,
    "green": Fore.GREEN,
    "blue": Fore.BLUE,
    "yellow": Fore.YELLOW,
}

def make_repository(config) -> SummaryRepository:
    backend = config["backend"]
    if backend == "save":
        from .saving import SavingRepository
        return SavingRepository()
    if backend == "log":
        from .logger import LoggingRepository
        colour_name = config.get("colour", "red")
        try:
            colour = _COLOURS[colour_name]
        except KeyError:
            raise ValueError(f"unknown colour: {colour_name!r}") from None
        return LoggingRepository(colour=colour)
    raise ValueError(f"unknown backend: {backend!r}")