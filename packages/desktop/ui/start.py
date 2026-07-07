# packages/ui/start.py
from dataclasses import asdict

from app_core import summarize, SummarizeRequest, SummaryRepository

def start(repo: SummaryRepository):
    numbers = [4, 8, 15, 16, 23, 42]
    summary = summarize(SummarizeRequest(numbers))
    repo.save(summary)