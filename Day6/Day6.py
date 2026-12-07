# AoC 2026 Day 6
#Challenge 1 = 1552
#Challenge 2 = (28,53)

import sys
import os
from collections import deque

# Looked this up for python.
from dataclasses import dataclass, field
from typing import Any, List

@dataclass
class Node:
    value: Any
    r: Any
    c: Any
    neighbors: List['Node'] = field(default_factory=list)

nodeList = []

def buildLightNodeFromData(line):
    light_list = []
    lights = line.split(',')

    for l in lights:
        if '-' in l:
            ll = l.split('-')
            for light in ll:
                light_list.append(light)
        else:
            light_list.append(l)

    newNode = Node(int(light_list[0]),0,0)

    for l in light_list[1:]:
        newNode.neighbors.append(int(l))

    nodeList.append(newNode)
    return    

def find_graph_center(node_map: dict[int, Node]) -> list[int]:
    distList = {}

    # each node find neighbor distances
    for start_node in node_map:
        
        distances = {start_node: 0}
        queue = deque([start_node])

        while queue:
            current = queue.popleft()
            for neighbor in node_map[current].neighbors:
                if neighbor not in distances:
                    distances[neighbor] = distances[current] + 1
                    queue.append(neighbor)
        
        distList[start_node] = max(distances.values())

    min_dist = min(distList.values())

    center_nodes = []

    for node, d in distList.items():
        if d == min_dist:
            center_nodes.append(node)

    return center_nodes[0]
    

def p1(f):
    ret = 0
    nodeList.clear()
    for line in f:
        buildLightNodeFromData(line.strip())

    node_map = {}
    for node in nodeList:
        node_map[node.value] = node

    for node in list(nodeList):
        for neighbor_val in node.neighbors:
            if neighbor_val not in node_map:
                new_node = Node(value=neighbor_val,c=0,r=0)
                node_map[neighbor_val] = new_node
                nodeList.append(new_node)

            neighbor_node = node_map[neighbor_val]
            if node.value not in neighbor_node.neighbors:
                neighbor_node.neighbors.append(node.value)

    ret = find_graph_center(node_map)

    return ret

with open(os.path.join(sys.path[0], "input.txt"), "r") as f:
    print("Challenge 1 = ",p1(f))



def get_grid_pos(graph):
    # Pick a corner node (degree == 2) to anchor at (0, 0)
    corner = next(n for n, d in graph.degree() if d == 2)
    pos = {corner: (0, 0)}
    
    # Place its two neighbors along +x and -y
    n1, n2 = list(graph.neighbors(corner))
    pos[n1] = (1, 0)
    pos[n2] = (0, -1)
    
    queue = deque([n1, n2])
    while queue:
        curr = queue.popleft()
        cx, cy = pos[curr]
        
        for nxt in graph.neighbors(curr):
            if nxt in pos:
                continue
            
            placed = [p for p in graph.neighbors(nxt) if p in pos]
            
            if len(placed) >= 2:
                # p1 and p2 are adjacent to nxt; find the placed node adjacent to BOTH p1 and p2
                p1, p2 = placed[:2]
                opp = next(
                    n for n in graph.neighbors(p1)
                    if n in pos and n in graph.neighbors(p2)
                )
                x1, y1 = pos[p1]
                x2, y2 = pos[p2]
                ox, oy = pos[opp]
                pos[nxt] = (x1 + x2 - ox, y1 + y2 - oy)
            else:
                # Straight continuation along the grid edge
                prev = next(p for p in graph.neighbors(curr) if p in pos)
                px, py = pos[prev]
                pos[nxt] = (cx + (cx - px), cy + (cy - py))
                
            queue.append(nxt)
            
    return pos


def get_grid_coordinates( node_map: dict[int, "Node"]) -> dict[int, tuple[int, int]]:    
    corners = [val for val, node in node_map.items() if len(node.neighbors) == 2]
    if not corners:
        raise ValueError("No corner nodes found; graph is not a standard grid.")
    top_left_val = corners[0]

    coords = {top_left_val: (0, 0)}
    visited = {top_left_val}

    curr = node_map[top_left_val].neighbors[0]

    col = 1
    while curr is not None:
        coords[curr] = (0, col)
        visited.add(curr)
        
        if len(node_map[curr].neighbors) == 2:
            break
            
        next_in_row = [
            n for n in node_map[curr].neighbors 
            if n not in visited and len(node_map[n].neighbors) <= 3
        ]
        curr = next_in_row[0] if next_in_row else None
        col += 1

    row = 0
    while len(visited) < len(node_map):
        prev_row_nodes = [
            val for val, (r, c) in sorted(coords.items(), key=lambda x: x[1][1]) 
            if r == row
        ]
        row += 1
        
        for col_idx, above_val in enumerate(prev_row_nodes):
            below_candidates = [n for n in node_map[above_val].neighbors if n not in visited]
            if below_candidates:
                below_val = below_candidates[0]
                coords[below_val] = (row, col_idx)
                visited.add(below_val)

    return coords


def get_all_symmetries(nodes, anchor=(0, 0)):
    ar, ac = anchor
    
    rel_nodes = {k: (r - ar, c - ac) for k, (r, c) in nodes.items()}
    
    bases = {
        "rot_0": rel_nodes,
        "flip_rot_0": {k: (r, -c) for k, (r, c) in rel_nodes.items()}
    }
    
    symmetries = {}
    for prefix, base in bases.items():
        symmetries[prefix] =                     { k: (r + ar, c + ac) for k, (r, c) in base.items() }
        symmetries[prefix.replace("0", "90")] =  { k: (c + ar, -r + ac) for k, (r, c) in base.items() }
        symmetries[prefix.replace("0", "180")] = { k: (-r + ar, -c + ac) for k, (r, c) in base.items() }
        symmetries[prefix.replace("0", "270")] = { k: (-c + ar, r + ac) for k, (r, c) in base.items() }
        
    return symmetries

def translate_map(nodes, anchor_node, target_pos):
    curr_r, curr_c = nodes[anchor_node]
    target_r, target_c = target_pos
    
    dr = target_r - curr_r
    dc = target_c - curr_c
    
    result = {}
    for node, (r, c) in nodes.items():
        result[node] = (r + dr, c + dc)
        
    return result

def p2(f):
    ret = 0
    nodeList.clear()
    for line in f:
        buildLightNodeFromData(line.strip())

    node_map = {}
    for node in nodeList:
        node_map[node.value] = node

    for node in list(nodeList):
        for neighbor_val in node.neighbors:
            if neighbor_val not in node_map:
                new_node = Node(value=neighbor_val,r=0,c=0)
                node_map[neighbor_val] = new_node
                nodeList.append(new_node)

            neighbor_node = node_map[neighbor_val]
            if node.value not in neighbor_node.neighbors:
                neighbor_node.neighbors.append(node.value)

    coordinates = get_grid_coordinates(node_map)

    ## SAMPLE
    # shift_map = translate_map(coordinates, 1, (11,20))
    # all_maps = get_all_symmetries(shift_map, (11,20))
    # for i in all_maps.keys():
    #     if all_maps[i][1] == (11,20) and all_maps[i][2] == (10,22) and all_maps[i][3] == (12,20):
    #         ret = all_maps[i][7]

    shift_map = translate_map(coordinates, 1, (47,30))
    all_maps = get_all_symmetries(shift_map, (47,30))
    for i in all_maps.keys():
        if all_maps[i][1] == (47,30) and all_maps[i][2] == (29,59) and all_maps[i][3] == (56,35):
            ret = all_maps[i][2026]          

    return ret

with open(os.path.join(sys.path[0], "input.txt"), "r") as f:
    print("Challenge 2 = ",p2(f))
