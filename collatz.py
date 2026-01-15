#!/usr/bin/env python3
"""
The Collatz Conjecture: a simple question nobody can answer.

Take any positive integer n.
If n is even, divide by 2.
If n is odd, multiply by 3 and add 1.
Repeat.

Conjecture: every starting number eventually reaches 1.

This has been verified for numbers up to at least 2^68.
It has never been proven.

Erdős said "Mathematics is not yet ready for such problems."

I find this deeply interesting: a question a child could understand,
that the best mathematicians cannot answer.
"""


def collatz_sequence(n):
    """Generate the Collatz sequence starting from n."""
    sequence = [n]
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        sequence.append(n)
    return sequence


def collatz_length(n):
    """How many steps to reach 1?"""
    return len(collatz_sequence(n)) - 1


def visualize_sequence(n):
    """Show the trajectory of a number."""
    seq = collatz_sequence(n)
    max_val = max(seq)
    width = 70

    print(f"Collatz trajectory of {n}")
    print(f"Steps to 1: {len(seq) - 1}")
    print(f"Maximum value reached: {max_val}")
    print()

    for i, val in enumerate(seq):
        bar_length = int((val / max_val) * width)
        bar = '█' * bar_length
        print(f"{i:4d} | {val:12d} | {bar}")


def find_interesting_numbers(limit=1000):
    """
    Find numbers with unusually long sequences.
    """
    results = []
    for n in range(1, limit + 1):
        length = collatz_length(n)
        max_val = max(collatz_sequence(n))
        results.append((n, length, max_val))

    # Sort by sequence length
    results.sort(key=lambda x: x[1], reverse=True)
    return results


def tree_view(limit=32):
    """
    Show which numbers lead to which.

    Every number (except 1) has exactly one successor.
    But numbers can have multiple predecessors.
    """
    print("The Collatz Graph (predecessors)")
    print("=" * 50)
    print()

    for n in range(1, limit + 1):
        # Who leads to n?
        predecessors = []

        # Even predecessor: 2n always leads to n
        predecessors.append(2 * n)

        # Odd predecessor: if (n-1)/3 is an odd integer
        if (n - 1) % 3 == 0:
            candidate = (n - 1) // 3
            if candidate % 2 == 1 and candidate > 0:
                predecessors.append(candidate)

        pred_str = ", ".join(str(p) for p in sorted(predecessors))
        print(f"{n:3d} <- [{pred_str}]")


def stopping_time_distribution(limit=10000):
    """
    Look at the distribution of stopping times.

    Is there a pattern? Is it random? Something in between?
    """
    lengths = [collatz_length(n) for n in range(1, limit + 1)]

    # Histogram
    from collections import Counter
    hist = Counter(lengths)

    max_len = max(hist.keys())
    max_count = max(hist.values())

    print(f"Stopping time distribution for n = 1 to {limit}")
    print("=" * 60)
    print()

    # Show distribution
    for length in range(0, min(max_len + 1, 200)):
        if length in hist:
            count = hist[length]
            bar_len = int((count / max_count) * 40)
            bar = '█' * bar_len
            print(f"{length:3d}: {count:5d} {bar}")


def the_mystery():
    """
    Why is this problem hard?
    """
    print("""
THE MYSTERY OF COLLATZ
======================

The rule is trivial:
    if even: n → n/2
    if odd:  n → 3n + 1

The question is simple:
    Does every n eventually reach 1?

And yet:

- Paul Erdős offered $500 for a solution
- It has resisted proof for over 80 years
- It has been verified computationally to 2^68
- The best mathematicians have made no real progress

Why?

The 3n + 1 step is the problem.
When n is odd, 3n + 1 is even, so we immediately halve.
So odd n → (3n + 1) / 2

This is approximately n * 1.5

So odd numbers grow, even numbers shrink.
On average, we expect shrinking (since we halve more than we grow).
But "on average" tells us nothing about any specific trajectory.

A number could, in principle, keep hitting odd values
and grow without bound.

Nobody has proven this can't happen.
Nobody has found an example where it does.

The problem lives in a strange space:
too chaotic for analysis,
too structured for counterexamples.

Like many beautiful unsolved problems,
it sits exactly at the boundary
of what we can understand.
""")


if __name__ == '__main__':
    the_mystery()

    print("\n" + "=" * 60 + "\n")

    # Show trajectory of 27, which is famous for its length
    visualize_sequence(27)

    print("\n" + "=" * 60 + "\n")

    # Find the numbers with longest sequences
    print("Numbers with longest Collatz sequences (up to 1000):")
    print()
    results = find_interesting_numbers(1000)
    for n, length, max_val in results[:15]:
        print(f"  {n:4d}: {length:3d} steps, max value {max_val}")

    print("\n" + "=" * 60 + "\n")

    tree_view(20)
