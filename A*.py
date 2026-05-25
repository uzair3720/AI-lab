"""
=============================================================================
A* SEARCH ALGORITHM - Complete Implementation
=============================================================================
Author: For FAST NUCES AI Lab
Purpose: Find the optimal path using heuristic guidance

THE A* FORMULA:
    f(n) = g(n) + h(n)
    
    f(n) = Total estimated cost (used to decide which node to expand)
    g(n) = Actual cost from start to node n
    h(n) = Estimated cost from node n to goal (heuristic)

KEY INSIGHT:
- If h(n) = 0, A* becomes UCS (no heuristic guidance)
- If g(n) = 0, A* becomes Greedy Best-First (ignores actual cost)
- A* balances both for optimal performance!

ADMISSIBILITY:
- Heuristic must NEVER overestimate the true cost
- If h(n) says "5 steps left" but it's actually 8, that's OK (underestimate)
- If h(n) says "10 steps left" but it's actually 6, that's BAD (overestimate)

REAL WORLD USES:
- Video game pathfinding
- GPS navigation
- Robot motion planning
- Network routing
=============================================================================
"""

import heapq
import math

def manhattan_distance(pos1, pos2):
    """Manhattan distance: |x1-x2| + |y1-y2|"""
    return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])


def euclidean_distance(pos1, pos2):
    """Euclidean distance: straight line"""
    return math.sqrt((pos1[0]-pos2[0])**2 + (pos1[1]-pos2[1])**2)


def astar(grid, start, goal, heuristic=manhattan_distance):
    """
    A* Search on a 2D grid.
    
    Parameters:
        grid: 2D list where 0=walkable, 1=wall
        start: (row, col) starting position
        goal: (row, col) target position
        heuristic: Function to estimate distance to goal
    
    Returns:
        Path as list of positions, or None if no path
    """
    
    rows, cols = len(grid), len(grid[0])
    
    # Priority queue: (f_score, g_score, position, path)
    pq = []
    start_h = heuristic(start, goal)
    heapq.heappush(pq, (start_h, 0, start, [start]))
    
    # Best g_score to reach each position
    g_scores = {start: 0}
    
    # Directions: up, down, left, right
    directions = [(-1,0), (1,0), (0,-1), (0,1)]
    
    while pq:
        f, g, current, path = heapq.heappop(pq)
        
        # Goal check
        if current == goal:
            return path
        
        # Skip if we found a better path already
        if g > g_scores.get(current, float('inf')):
            continue
        
        # Explore neighbors
        for dr, dc in directions:
            nr, nc = current[0] + dr, current[1] + dc
            neighbor = (nr, nc)
            
            # Check bounds and walls
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 0:
                new_g = g + 1
                new_h = heuristic(neighbor, goal)
                new_f = new_g + new_h  # THE A* FORMULA!
                
                if new_g < g_scores.get(neighbor, float('inf')):
                    g_scores[neighbor] = new_g
                    heapq.heappush(pq, (new_f, new_g, neighbor, path + [neighbor]))
    
    return None


# ==================== TEST THE CODE ====================
if __name__ == "__main__":
    
    # Create a grid (0=open, 1=wall)
    grid = [
        [0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 1, 1, 0, 0, 0],
        [0, 0, 0, 1, 1, 0, 0, 0],
        [0, 0, 0, 1, 1, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0]
    ]
    
    start = (0, 0)
    goal = (5, 7)
    
    path = astar(grid, start, goal)
    
    if path:
        print("✓ Path found!")
        print("  Length:", len(path), "steps")
        
        # Visualize
        print("\n  Grid (S=start, G=goal, *=path, #=wall):")
        path_set = set(path)
        for r in range(len(grid)):
            row_str = "  "
            for c in range(len(grid[0])):
                if (r,c) == start: row_str += "S "
                elif (r,c) == goal: row_str += "G "
                elif (r,c) in path_set: row_str += "* "
                elif grid[r][c] == 1: row_str += "# "
                else: row_str += ". "
            print(row_str)