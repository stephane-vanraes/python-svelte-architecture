# packages/core/tests/test_calc.py
import pytest

from app_core import summarize, SummarizeRequest, Summary


@pytest.mark.parametrize("numbers, expected", [
    ([4, 8, 15, 16, 23, 42], Summary(count=6, total=108, mean=18.0, minimum=4, maximum=42)),
    ([7], Summary(count=1, total=7,   mean=7.0,  minimum=7,  maximum=7)),
    ([1, 2], Summary(count=2, total=3,   mean=1.5,  minimum=1,  maximum=2)),
    ([-5, 0, 5], Summary(count=3, total=0,   mean=0.0,  minimum=-5, maximum=5)),
])
def test_summarize(numbers, expected):
    assert summarize(SummarizeRequest(numbers)) == expected


def test_summarize_empty():
    result = summarize(SummarizeRequest([]))
    assert result == Summary(count=0, total=0.0, mean=None, minimum=None, maximum=None)