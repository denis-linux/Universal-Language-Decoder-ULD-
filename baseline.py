"""Synthetic structural decipherment baseline; not a natural-language translator."""
import argparse
import numpy as np
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import cdist

def corpus(rng, p, n):
    counts = np.zeros_like(p)
    x = int(rng.integers(len(p)))
    for _ in range(n):
        y = rng.choice(len(p), p=p[x])
        counts[x, y] += 1
        x = y
    return counts

def profile(c):
    out = c / np.maximum(c.sum(axis=1, keepdims=True), 1)
    incoming = c.T / np.maximum(c.T.sum(axis=1, keepdims=True), 1)
    return np.concatenate([np.sort(out, axis=1), np.sort(incoming, axis=1)], axis=1)

def run(seed, v, n, null):
    rng = np.random.default_rng(seed)
    p = rng.dirichlet(np.ones(v)*0.4, size=v)
    q = rng.dirichlet(np.ones(v)*0.4, size=v) if null else p
    key = rng.permutation(v)
    a = corpus(rng, p, n)
    b0 = corpus(rng, q, n)
    b = np.empty_like(b0)
    b[np.ix_(key, key)] = b0
    rows, cols = linear_sum_assignment(cdist(profile(a), profile(b)))
    acc = float(np.mean(cols == key[rows]))
    print({"seed": seed, "vocab": v, "transitions_per_corpus": n,
           "null": null, "accuracy": acc, "chance": 1/v})
    return acc

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--vocab", type=int, default=12)
    parser.add_argument("--steps", type=int, default=50000)
    parser.add_argument("--null", action="store_true")
    args = parser.parse_args()
    if args.vocab < 2 or args.steps < 1:
        parser.error("vocab >= 2 and steps >= 1 required")
    run(args.seed, args.vocab, args.steps, args.null)
