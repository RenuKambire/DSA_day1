#It is a graph traversal technique that visits vertices level by level.
#BFS uses a Queue data structure
#First In, First Out
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F', 'G'],
    'D': ['B'],
    'E': ['B'],
    'F': ['C'],
    'G': ['C']
}

visited = set()
queue = ['A']

# Repeat while queue is not empty
while queue:

    # Remove the first node
    node = queue.pop(0)

    # Check if the node is not visited
    if node not in visited:

        # Mark the node as visited
        visited.add(node)

        # Print the node
        print(node)

        # Visit all adjacent nodes
        for neighbour in graph[node]: # graph[node] gives us the list of adjacent nodes.

            # If neighbour is not visited
            if neighbour not in visited:

                # Add neighbour to queue
                queue.append(neighbour)
