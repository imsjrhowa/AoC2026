
# AoC 2026 Day 12
# Challenge 1
# Challenge 2

import sys
import os
import heapq

from collections import deque
from functools import lru_cache


def read_rooms(f):
    rooms = {}

    lines = []
    for line in f:
        line = line.strip()
        if line:
            lines.append(line)

    i = 0

    while i < len(lines):
        room_name = lines[i].split('"')[1]
        i += 1

        grid1 = []
        size = len(lines[i])

        for row in lines[i:i + size]:
            grid1.append(list(row))

        i += size

        grid2 = []

        for row in lines[i:i + size]:
            grid2.append(list(row))

        i += size

        rooms[room_name] = {
            "r": grid1,
            "m": grid2
        }

    return rooms

def mundane_distances(grid):

    mid = len(grid) // 2

    portals = {
        "N": (0, mid),
        "E": (mid, len(grid[0]) - 1),
        "S": (len(grid) - 1, mid),
        "W": (mid, 0)
    }

    distances = {}

    directions = [
        (0, 1),
        (0, -1),
        (1, 0),
        (-1, 0)
    ]

    # BFS from each doorway
    for start_name, start in portals.items():

        queue = deque([
            (start[0], start[1], 0)
        ])

        visited = {start}

        while queue:

            row, col, distance = queue.popleft()

            # Check if we reached another doorway
            for end_name, end in portals.items():

                if (row, col) == end:
                    distances[(start_name, end_name)] = distance

            # Explore neighbors
            for dr, dc in directions:

                nr = row + dr
                nc = col + dc

                if (0 <= nr < len(grid) and 0 <= nc < len(grid[0]) and grid[nr][nc] == '.' and (nr, nc) not in visited):
                    visited.add((nr, nc))
                    queue.append((nr, nc, distance + 1))

    return distances


def recursive_shortest_path(rooms, expansions):

    @lru_cache(maxsize=None)
    def calculate(room_name, depth):

        # Base case: mundane room
        if depth == 0:
            grid = rooms[room_name]["m"]
            return tuple(sorted( mundane_distances(grid).items()))

        # Recursive room
        grid = rooms[room_name]["r"]

        height = len(grid)
        width = len(grid[0])

        graph = {}

        # Add an edge between two portal nodes
        def add_edge(a, b, distance):

            graph.setdefault(a, [])
            graph.setdefault(b, [])

            graph[a].append((b, distance))
            graph[b].append((a, distance))

        # Build each child room's internal connections
        for r in range(height):
            for c in range(width):

                child_name = grid[r][c]

                child_distances = dict(
                    calculate(child_name, depth - 1)
                )

                # Each child has four possible portals
                for side in ("N", "E", "S", "W"):
                    graph.setdefault((r, c, side), [])

                # Add each connection only once
                for (a, b), distance in child_distances.items():

                    if a < b:
                        add_edge(
                            (r, c, a),
                            (r, c, b),
                            distance
                        )

        # Connect neighboring rooms
        for r in range(height):
            for c in range(width):

                # Connect east and west doorways
                if c + 1 < width:
                    # distance of 1
                    add_edge( (r, c, "E"), (r, c + 1, "W"), 1 )

                # Connect north and south doorways
                if r + 1 < height:
                    # distance of 1
                    add_edge( (r, c, "S"), (r + 1, c, "N"), 1 )

        # Find the four outside portals
        mid_r = height // 2
        mid_c = width // 2

        portals = {
            "N": (0, mid_c, "N"),
            "E": (mid_r, width - 1, "E"),
            "S": (height - 1, mid_c, "S"),
            "W": (mid_r, 0, "W")
        }

        result = {}

        # Dijkstra from each outside portal
        for start_name, start_node in portals.items():

            distances = { start_node: 0 }
            queue = [(0, start_node)]

            while queue:

                distance, node = heapq.heappop(queue)

                if distance != distances[node]:
                    continue

                for neighbor, cost in graph.get(node, []):

                    new_distance = distance + cost

                    if new_distance < distances.get(neighbor, float("inf")):

                        distances[neighbor] = new_distance

                        heapq.heappush(queue, (new_distance, neighbor))

            # Save distances to other outside portals
            for end_name, end_node in portals.items():
                if end_node in distances:
                    result[(start_name, end_name)] = (distances[end_node])
        
        return tuple(sorted(result.items()))

    # The initial ROOM "T" recursive map always used as the start.
    # Therefore 8 expansions means depth 9:
    # 8 recursive replacements + final mundane deployment.
    distances = dict(calculate("T", expansions + 1))    
    print(calculate.cache_info())
    return distances.get(("W", "E"), 0)


def p1(f):
    ret = 0
    rooms = read_rooms(f)
    ret = recursive_shortest_path(rooms, 8)
    print("Shortest path:", ret, "steps")
    return ret

with open(os.path.join(sys.path[0], "input.txt"), "r") as f:
    print("Challenge 1 =", p1(f))


def p2(f):
    ret = 0
    return ret

with open(os.path.join(sys.path[0], "input.txt"), "r") as f:
    print("Challenge 2 =", p2(f))