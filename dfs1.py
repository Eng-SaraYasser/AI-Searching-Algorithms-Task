def dfs_with_path(graph, start):
    visited = {node: False for node in graph}

    stack = [(start, [start])]

    print("Depth-First Search (DFS)")

    while stack:
        current, path = stack.pop()

        if not visited[current]:
            visited[current] = True

            p = " -> ".join(map(str, path))
            print(f"Node: {current}, Path: {p}")
 
            for neighbor in graph[current]:
                if not visited[neighbor]:
                    stack.append((neighbor, path + [neighbor]))


graph = {
    0: [1, 2],
    1: [0, 3, 4],
    2: [0, 4],
    3: [1],
    4: [1, 2]
}

dfs_with_path(graph, 0)