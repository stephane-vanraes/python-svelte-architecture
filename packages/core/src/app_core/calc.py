from app_core.models import Summary, SummarizeRequest

def summarize(request: SummarizeRequest) -> Summary:
    numbers = request.numbers

    if not numbers:
        return Summary(
            count=0,
            total=0.0,
            mean=None,
            minimum=None,
            maximum=None,
        )

      count = len(numbers)
    total = sum(numbers)

    return Summary(
        count=count,
        total=total,
        mean=total / count,
        minimum=min(numbers),
        maximum=max(numbers),
    )