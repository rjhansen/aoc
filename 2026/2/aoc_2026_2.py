#!/usr/bin/env python3

"""Implements a solution for the 2026 Advent of Code, Day 2.

Usage: $ aoc_2026_2 < input.txt

Day two of the Advent of Code asks us to read in waypoints on a
map and compute the distance traveled along those waypoints. Then it
asks us to rearrange the waypoints so that at each waypoint the most
expensive remaining waypoint will be selected."""

import re
import sys
from typing import Final


class MalformedInput(Exception):
    """Used to signal malformed input."""


# Used to sanity-check inputs.
_RX: Final[re.Pattern[str]] = re.compile("^[roygbv]*$")

# There's undoubtedly a more mathematically elegant way to
# represent distances than a set of adjacency lists, but
# adjacency lists are simple to understand and fairly
# efficient.
#
# (Technically this is a distance dict, not a set of adjacency
# lists, but that's small potatoes.)
_ADJACENCIES: Final[dict[str, dict[str, int]]] = {
    "r": {"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5},
    "o": {"r": 5, "o": 6, "y": 1, "g": 2, "b": 3, "v": 4},
    "y": {"r": 4, "o": 5, "y": 6, "g": 1, "b": 2, "v": 3},
    "g": {"r": 3, "o": 4, "y": 5, "g": 6, "b": 1, "v": 2},
    "b": {"r": 2, "o": 3, "y": 4, "g": 5, "b": 6, "v": 1},
    "v": {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6},
}


def find_cost_for_route(route: str) -> int:
    """Given a route, compute its cost."""
    accumulator: int = 0
    state: str = "r"
    for character in route:
        accumulator += _ADJACENCIES[state][character]
        state = character
    return accumulator


def pessimize_route(route: str) -> str:
    """Given a route, pessimize it according to a greedy algorithm.
    The route returned is guaranteed to be pessimal, at least as
    applied to this specific set of adjacencies."""
    counts: dict[str, int] = {}
    state: str = "r"
    new_route: list[str] = []

    def find_pessimal(state: str) -> str:
        pessimal: tuple[int, str] = (0, "")
        for waypoint in counts:
            distance = _ADJACENCIES[state][waypoint]
            if distance > pessimal[0]:
                pessimal = (distance, waypoint)
        counts[pessimal[1]] -= 1
        if counts[pessimal[1]] <= 0:
            del counts[pessimal[1]]
        return pessimal[1]

    for point in route:
        counts[point] = counts.get(point, 0) + 1
    for _ in range(len(route)):
        state = find_pessimal(state)
        new_route.append(state)
    return "".join(new_route)


if __name__ == "__main__":
    try:
        _INPUT: Final[str] = input().strip().lower()
        if not _RX.match(_INPUT):
            raise MalformedInput()
    except EOFError:
        print("no input -- aborting", file=sys.stderr)
        sys.exit(1)
    except MalformedInput:
        print("bad input -- aborting", file=sys.stderr)
        sys.exit(1)

    _PESSIMIZED: Final[str] = pessimize_route(_INPUT)
    print(f"""Current cost:     {find_cost_for_route(_INPUT)}
Pessimized cost:  {find_cost_for_route(_PESSIMIZED)}""")
