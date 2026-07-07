from typing import Protocol
from .models import Summary

class SummaryRepository(Protocol):
  def save(self, summary: Summary) -> None: ...


