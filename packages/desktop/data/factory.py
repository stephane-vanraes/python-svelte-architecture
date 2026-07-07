# packages/data/factory.py
from app_core import SummaryRepository
from colorama import Fore

def make_repository(config) -> SummaryRepository:
    backend = config["backend"]
    if backend == "save":
        from .saving import SavingRepository
        return SavingRepository()
    if backend == "log":
        from .logger import LoggingRepository
        return LoggingRepository(colour=Fore.BLUE)
    raise ValueError(f"unknown backend: {backend!r}")