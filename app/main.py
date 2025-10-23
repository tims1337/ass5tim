
from __future__ import annotations
from typing import List

def transform(data: List[float]) -> List[float]:
    if not data:
        return []
    mn, mx = min(data), max(data)
    if mx == mn:
        return [0.0 for _ in data]
    return [(x - mn) / (mx - mn) for x in data]

def mean(data: List[float]) -> float:
    if not data:
        return 0.0
    return sum(data) / len(data)

if __name__ == "__main__":
    sample = [10, 20, 30, 40, 50]
    norm = transform(sample)
    print("Normalized:", norm)
    print("Mean:", mean(sample))
