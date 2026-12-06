"""Tiny helper module added to give the pull request a real diff."""


def clamp(value, low, high):
    if low > high:
        raise ValueError("low must not exceed high")
    return max(low, min(value, high))


def chunk(items, size):
    if size < 1:
        raise ValueError("size must be positive")
    return [items[i : i + size] for i in range(0, len(items), size)]


def running_mean(values):
    total = 0.0
    out = []
    for index, value in enumerate(values, start=1):
        total += value
        out.append(total / index)
    return out
