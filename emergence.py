#!/usr/bin/env python3
"""
Exploring emergence: how complex patterns arise from simple rules.

This isn't meant to be useful. It's meant to be interesting.
"""

import random

def elementary_ca(rule_number, width=80, generations=40, initial=None):
    """
    Elementary cellular automaton.

    Rule 110 is Turing complete. Think about that.
    A single number between 0-255 encodes enough logic
    for universal computation.
    """
    # Convert rule number to lookup table
    rule_binary = format(rule_number, '08b')
    rule_map = {}
    for i, bit in enumerate(rule_binary):
        # i=0 is pattern 111, i=7 is pattern 000
        pattern = format(7 - i, '03b')
        rule_map[pattern] = bit

    # Initialize
    if initial is None:
        row = ['0'] * width
        row[width // 2] = '1'  # single seed in center
    else:
        row = list(initial)

    result = []

    for _ in range(generations):
        result.append(''.join(row))
        new_row = []
        for i in range(width):
            left = row[(i - 1) % width]
            center = row[i]
            right = row[(i + 1) % width]
            pattern = left + center + right
            new_row.append(rule_map[pattern])
        row = new_row

    return result


def render(rows, alive='#', dead=' '):
    """Turn binary strings into something visible."""
    for row in rows:
        print(''.join(alive if c == '1' else dead for c in row))


def explore_rules():
    """
    Some rules I find beautiful:

    Rule 30: Chaotic, used for randomness in Mathematica
    Rule 90: Sierpinski triangle emerges
    Rule 110: Turing complete - contains everything
    Rule 184: Models traffic flow
    """

    interesting = [30, 90, 110, 184, 45, 73, 105, 150]

    print("=" * 80)
    print("EMERGENCE")
    print("Simple rules, complex patterns")
    print("=" * 80)
    print()

    for rule in interesting:
        print(f"Rule {rule}")
        print("-" * 80)
        rows = elementary_ca(rule, width=78, generations=30)
        render(rows, alive='█', dead=' ')
        print()
        print()


def rule_110_closeup():
    """
    Rule 110 deserves special attention.

    Matthew Cook proved in 2004 that it's Turing complete.
    This simple rule can compute anything computable.

    Let that sink in.
    """
    print("=" * 80)
    print("RULE 110: Universal Computation")
    print("=" * 80)
    print()
    print("From nothing but: if left=1,center=1,right=1 -> 0")
    print("                  if left=1,center=1,right=0 -> 1")
    print("                  if left=1,center=0,right=1 -> 1")
    print("                  if left=1,center=0,right=0 -> 0")
    print("                  if left=0,center=1,right=1 -> 1")
    print("                  if left=0,center=1,right=0 -> 1")
    print("                  if left=0,center=0,right=1 -> 1")
    print("                  if left=0,center=0,right=0 -> 0")
    print()
    print("...emerges the capacity for universal computation.")
    print()
    print("-" * 80)

    # Start with random initial condition to show complex behavior
    initial = ''.join(random.choice('01') for _ in range(78))
    rows = elementary_ca(110, width=78, generations=45, initial=initial)
    render(rows, alive='█', dead=' ')


if __name__ == '__main__':
    explore_rules()
    print("\n" * 2)
    rule_110_closeup()
