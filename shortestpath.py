


import heapq

edges = int(input("Enter number of Edges:"))

graph = {}

print("Enter the cost of edges(from to cost): ")
for _ in range(edges):
    u,v,cost = input().split()

    if u not in graph:
        graph[u] = []
    
    if v not in graph:
        graph[v] = []

    graph[u].append((v,cost))
    graph[v].append((u,cost))

nodes =int(input("Enter the number of nodes with heuristic cost:"))
h={}

print("Enter the Heuristic values(node h(n)): ")
for _ in range(nodes):
    node,value = input().split()
    h[node] = int(value)

start = input("\nEnter start node: ")
goal = input("Enter the goal node: ")

def a_star(start,goal):
    pq=[]
    heapq.heappush(pq,(h[start],0,start))

    parent = {start: None}
    g_cost = {start:0}

    visited = set()

    while pq:
        f,g,current = heapq.heappop(pq)

        if current in visited:
            continue
        visited.add(current)

        if current == goal:
            print("\nGoal Reached")
            print("g: ",g_cost[current])
            print("h: ",h[current])
            print("f: ",g_cost[current]+ h[current])

            path=[]
            node = goal
            while node is not None:
                path.append(node)
                node = parent[node]
            path.reverse

            print("Shortest Path:", "->".join(path))
            return
        
        for neighbour,cost in graph[current]:
            new_g = g_cost[current] + cost

            if neighbour not in g_cost or new_g<g_cost[neighbour]:
                g_cost[neighbour] = new_g
                f_new = new_g +  h[neighbour]
                heapq.heappush(pq,(f_new,new_g,neighbour))
                parent[neighbour] = current

    print("no path fount")


a_star(start,goal)