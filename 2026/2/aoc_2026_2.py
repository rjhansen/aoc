#!/usr/bin/env python3
# coding=UTF-8

"""Implements a solution for the 2026 Advent of Code, Day 2.

Usage: $ aoc_2026_2 < input.txt

Day two of the Advent of Code asks us to read in set waypoints on a
map and compute the distance traveled along those waypoints. Then it
asks us to rearrange the waypoints so that at each waypoint the most
expensive remaining waypoint will be selected."""

import re
import sys
from typing import Final

# Used to sanity-check inputs.
_RX: Final[re.Pattern[str]] = re.compile("^(r|o|y|g|b|v)*$")

# There's undoubtedly a more mathematically elegant way to
# represent distances than a set of adjacency lists, but
# adjacency lists are simple to understand and fairly
# efficient.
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
        if character not in _ADJACENCIES:
            print("bad input -- aborting")
            break
        accumulator += _ADJACENCIES[state][character]
        state = character
    return accumulator


def pessimize_route(route: str) -> str:
    """Given a route, pessimize it according to a greedy algorithm.
    Note that there are no guarantees this is the pessimal route: I
    have not proven the adjacency lists form a matroid."""
    counts: dict[str, int] = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}
    state: str = "r"
    new_route: str = ""

    def find_pessimal(state: str) -> str:
        remaining: set[str] = set()
        for key in _ADJACENCIES:
            if key in counts:
                remaining.add(key)
        pessimal: tuple[int, str] = (0, "")
        for waypoint in remaining:
            if counts[waypoint] == 0:
                continue
            distance = _ADJACENCIES[state][waypoint]
            if distance > pessimal[0]:
                pessimal = (distance, waypoint)
        counts[pessimal[1]] -= 1
        if counts[pessimal[1]] <= 0:
            del counts[pessimal[1]]
        return pessimal[1]

    for character in route:
        counts[character] += 1
    while sum(counts.values()):
        state = find_pessimal(state)
        new_route += state
    return new_route


if __name__ == "__main__":
    _INPUT: Final[str] = input().strip()
    if not _RX.match(_INPUT):
        print("malformed input -- aborting")
        sys.exit(-1)
    _PESSIMIZED: Final[str] = pessimize_route(_INPUT)
    print(f"Current route:    {_INPUT}")
    print(f"Current cost:     {find_cost_for_route(_INPUT)}")
    print(f"Pessimized route: {_PESSIMIZED}")
    print(f"Pessimized cost:  {find_cost_for_route(_PESSIMIZED)}")
