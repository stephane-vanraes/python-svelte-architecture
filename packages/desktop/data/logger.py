# packages/desktop/data/logger.py
from app_core import Summary
from colorama import Fore, Style


class LoggingRepository:
    def __init__(self, colour: str = Fore.RED):
        self.colour = colour

    def save(self, summary: Summary) -> None:
        print(self.colour + "\nlogging summary:" + Style.RESET_ALL)
        print(f"  count:   {summary.count}")
        print(f"  total:   {summary.total}")
        print(f"  mean:    {summary.mean}")
        print(f"  minimum: {summary.minimum}")
        print(f"  maximum: {summary.maximum}")