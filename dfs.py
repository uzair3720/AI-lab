"""
=============================================================================
DEPTH-FIRST SEARCH (DFS) - Complete Implementation
=============================================================================
Author: For FAST NUCES AI Lab
Purpose: Find A path from start to goal (not necessarily shortest!)

HOW DFS WORKS (Simple Explanation):
1. Start at the beginning
2. Pick ONE path and go as deep as possible
3. When you hit a dead end, BACKTRACK
4. Try another path from the last junction
5. Repeat until you find the goal

IMPORTANT FACTS:
- Uses a STACK (Last In, First Out)
- Does NOT guarantee shortest path
- Uses LESS memory than BFS

REAL WORLD USES:
- Solving mazes
- Game AI (exploring game trees)
- Detecting cycles in graphs
- Topological sorting
=============================================================================
"""

def dfs(graph, start, goal):
    """
    Find a path from start to goal using DFS.
    NOTE: This may NOT be the shortest path!
    
    Parameters:
        graph: Dictionary of node -> list of neighbors
        start: Starting node
        goal: Target node
    
    Returns:
        A path as a list, or None if no path exists
    """
    
    # ============ STEP 1: Setup ============
    # Create a stack (we use a list, adding/removing from end)
    stack = []
    stack.append( (start, [start]) )  # (node, path_to_node)
    
    # Keep track of visited nodes
    visited = set()
    
    # ============ STEP 2: Main Loop ============
    while len(stack) > 0:
        
        # Get the LAST item from stack (LIFO)
        current_node, path = stack.pop()  # pop() removes from END
        
        # Skip if already visited
        if current_node in visited:
            continue
        visited.add(current_node)
        
        # ============ STEP 3: Goal Check ============
        if current_node == goal:
            return path
        
        # ============ STEP 4: Add Neighbors to Stack ============
        neighbors = graph.get(current_node, [])
        
        for neighbor in neighbors:
            if neighbor not in visited:
                new_path = path + [neighbor]
                stack.append( (neighbor, new_path) )
    
    # ============ STEP 5: No Path Found ============
    return None


# ==================== BONUS: Recursive DFS ====================
def dfs_recursive(graph, current, goal, visited=None, path=None):
    """
    DFS using recursion - more elegant but uses more memory.
    """
    if visited is None:
        visited = set()
    if path is None:
        path = []
    
    visited.add(current)
    path = path + [current]
    
    if current == goal:
        return path
    
    for neighbor in graph.get(current, []):
        if neighbor not in visited:
            result = dfs_recursive(graph, neighbor, goal, visited, path)
            if result:
                return result
    
    return None


# ==================== TEST THE CODE ====================
if __name__ == "__main__":
    
    graph = {
        'A': ['B', 'C'],
        'B': ['A', 'D', 'E'],
        'C': ['A', 'F'],
        'D': ['B'],
        'E': ['B', 'F'],
        'F': ['C', 'E']
    }
    
    print("DFS (Iterative):", dfs(graph, 'A', 'F'))
    print("DFS (Recursive):", dfs_recursive(graph, 'A', 'F'))
    
    # Note: DFS might find A → B → E → F
    # But shortest path is A → C → F (only 2 steps!)
    # This shows DFS doesn't guarantee shortest path.