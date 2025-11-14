from queue import Queue

def bfs(graph, start):
    q = Queue()
    q.put(start)

    visited = {node: False for node in graph}
    visited[start] = True

   
    path = {start: [start]}

    print("Breadth-First Search (BFS)")

    while not q.empty():
        node = q.get()

    
        p = " -> ".join(map(str, path[node]))
        print(f"Node: {node}, Path: {p}")

        for neighbor in graph[node]:
            if not visited[neighbor]:
                visited[neighbor] = True
                path[neighbor] = path[node] + [neighbor]
                q.put(neighbor)

# Example graph
graph = {
    0: [1, 2],
    1: [0, 3, 4],
    2: [0, 4],
    3: [1],
    4: [1, 2]
}

bfs(graph, 0)