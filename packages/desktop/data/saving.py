# packages/desktop/data/saving.py
from app_core import Summary


class SavingRepository:
    def save(self, summary: Summary) -> None:
        print("\nsaving summary:")
        print(f"  count:   {summary.count}")
        print(f"  total:   {summary.total}")
        print(f"  mean:    {summary.mean}")
        print(f"  minimum: {summary.minimum}")
        print(f"  maximum: {summary.maximum}")