import math

def probabilities(scores: dict[str, float], temperature: float) -> dict[str, float]:
    scaled = {t: math.exp(s / temperature) for t, s in scores.items()}
    total = sum(scaled.values())
    return {t: round(v / total, 2) for t, v in scaled.items()}

scores = {"401": 3.0, "403": 2.0, "500": 1.0}

if __name__ == "__main__":
    for t in (0.2, 1.0, 2.0):
        print(t, probabilities(scores, t))
