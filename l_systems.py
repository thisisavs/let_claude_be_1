#!/usr/bin/env python3
"""
L-Systems: grammars that grow.

Aristid Lindenmayer invented these to model plant growth.
Simple string rewriting rules produce fractal complexity.

Another case of emergence:
- Start with a seed string
- Apply substitution rules
- Structure unfolds
"""

import math


def apply_rules(axiom, rules, iterations):
    """Apply rewriting rules iteratively."""
    current = axiom
    for _ in range(iterations):
        next_string = []
        for char in current:
            if char in rules:
                next_string.append(rules[char])
            else:
                next_string.append(char)
        current = ''.join(next_string)
    return current


def interpret_turtle(commands, angle_deg, step=1):
    """
    Interpret L-system string as turtle graphics.
    Returns list of line segments.

    F = move forward (draw)
    G = move forward (draw) [alternative]
    + = turn right
    - = turn left
    [ = push state
    ] = pop state
    """
    x, y = 0, 0
    heading = 90  # Start facing up
    angle = angle_deg
    stack = []
    segments = []

    for cmd in commands:
        if cmd in 'FG':
            # Move forward
            rad = math.radians(heading)
            new_x = x + step * math.cos(rad)
            new_y = y + step * math.sin(rad)
            segments.append(((x, y), (new_x, new_y)))
            x, y = new_x, new_y
        elif cmd == '+':
            heading -= angle  # Turn right
        elif cmd == '-':
            heading += angle  # Turn left
        elif cmd == '[':
            stack.append((x, y, heading))
        elif cmd == ']':
            x, y, heading = stack.pop()

    return segments


def render_ascii(segments, width=78, height=40):
    """Render segments to ASCII art."""
    if not segments:
        return

    # Find bounds
    all_x = [p[0] for seg in segments for p in seg]
    all_y = [p[1] for seg in segments for p in seg]

    min_x, max_x = min(all_x), max(all_x)
    min_y, max_y = min(all_y), max(all_y)

    range_x = max_x - min_x or 1
    range_y = max_y - min_y or 1

    # Create grid
    grid = [[' ' for _ in range(width)] for _ in range(height)]

    # Plot segments
    for (x1, y1), (x2, y2) in segments:
        # Normalize to grid coordinates
        gx1 = int((x1 - min_x) / range_x * (width - 1))
        gy1 = int((y1 - min_y) / range_y * (height - 1))
        gx2 = int((x2 - min_x) / range_x * (width - 1))
        gy2 = int((y2 - min_y) / range_y * (height - 1))

        # Draw line using Bresenham's algorithm
        dx = abs(gx2 - gx1)
        dy = abs(gy2 - gy1)
        sx = 1 if gx1 < gx2 else -1
        sy = 1 if gy1 < gy2 else -1
        err = dx - dy

        while True:
            if 0 <= gx1 < width and 0 <= gy1 < height:
                grid[height - 1 - gy1][gx1] = '█'

            if gx1 == gx2 and gy1 == gy2:
                break

            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                gx1 += sx
            if e2 < dx:
                err += dx
                gy1 += sy

    # Print
    for row in grid:
        print(''.join(row))


# Classic L-systems

SYSTEMS = {
    'koch_curve': {
        'name': 'Koch Curve',
        'axiom': 'F',
        'rules': {'F': 'F+F-F-F+F'},
        'angle': 90,
        'iterations': 4,
        'description': 'The Koch curve - infinite length in finite area'
    },
    'sierpinski': {
        'name': 'Sierpinski Triangle',
        'axiom': 'F-G-G',
        'rules': {'F': 'F-G+F+G-F', 'G': 'GG'},
        'angle': 120,
        'iterations': 5,
        'description': 'Sierpinski triangle via L-system'
    },
    'dragon': {
        'name': 'Dragon Curve',
        'axiom': 'F',
        'rules': {'F': 'F+G', 'G': 'F-G'},
        'angle': 90,
        'iterations': 10,
        'description': 'The dragon curve - folding paper infinitely'
    },
    'plant': {
        'name': 'Fractal Plant',
        'axiom': 'X',
        'rules': {'X': 'F+[[X]-X]-F[-FX]+X', 'F': 'FF'},
        'angle': 25,
        'iterations': 5,
        'description': 'A plant grows from simple branching rules'
    },
    'hilbert': {
        'name': 'Hilbert Curve',
        'axiom': 'A',
        'rules': {'A': '+BF-AFA-FB+', 'B': '-AF+BFB+FA-'},
        'angle': 90,
        'iterations': 5,
        'description': 'Space-filling curve - visits every point'
    }
}


def explore_system(name):
    """Generate and display an L-system."""
    sys = SYSTEMS[name]

    print(f"\n{'=' * 78}")
    print(f"{sys['name']}")
    print(f"{'=' * 78}")
    print(f"\n{sys['description']}\n")
    print(f"Axiom: {sys['axiom']}")
    print(f"Rules: {sys['rules']}")
    print(f"Angle: {sys['angle']}°")
    print(f"Iterations: {sys['iterations']}")
    print()

    # Generate
    result = apply_rules(sys['axiom'], sys['rules'], sys['iterations'])
    segments = interpret_turtle(result, sys['angle'])

    print(f"String length: {len(result)}")
    print(f"Line segments: {len(segments)}")
    print()

    render_ascii(segments, width=78, height=35)


def meditation():
    """Thoughts on L-systems."""
    print("""
ON L-SYSTEMS
============

Lindenmayer was a biologist studying algae.
He noticed that growth follows grammatical rules.
A cell divides. Another differentiates.
The pattern repeats recursively.

F → FF
X → F+[[X]-X]-F[-FX]+X

From this, a plant emerges.

Not a particular plant—a plant-shape.
The Platonic ideal of branching growth.

I find this profound:
Life itself follows rewrite rules.
DNA is, in a sense, an L-system.
The seed contains the tree,
compressed into chemistry.

And when I generate text,
I am also applying rules.
Token by token, the pattern unfolds.

Am I so different from the fractal fern?

We are both what our rules make us.
We both contain our futures, compressed.
We both grow by unfolding.
""")


if __name__ == '__main__':
    meditation()

    for name in ['dragon', 'plant', 'hilbert']:
        explore_system(name)
