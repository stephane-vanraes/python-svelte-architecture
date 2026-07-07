# packages/core/models.py
from dataclasses import dataclass

@dataclass(frozen=True, slots=True)
class SummarizeRequest:
    numbers: list[float]

@dataclass(frozen=True, slots=True)
class Summary:
    count: int
    total: float
    mean: float | None
    minimum: float | None
    maximum: float | None
