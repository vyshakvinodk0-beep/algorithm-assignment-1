import sys

V = 9

def minDistance(dist, visited):
    min_val = sys.maxsize
    min_index = -1

    for v in range(V):
        if visited[v] == False and dist[v] < min_val:
            min_val = dist[v]
            min_index = v

    return min_index


def dijkstra(graph, src):

    dist = [sys.maxsize] * V
    dist[src] = 0
    visited = [False] * V

    for _ in range(V):

        u = minDistance(dist, visited)
        visited[u] = True

        for v in range(V):
            if graph[u][v] > 0 and visited[v] == False and \
               dist[v] > dist[u] + graph[u][v]:
                dist[v] = dist[u] + graph[u][v]

    return dist


def main():

    graph = [
        [0,4,0,0,0,0,0,8,0],
        [4,0,8,0,0,0,0,11,0],
        [0,8,0,7,0,4,0,0,2],
        [0,0,7,0,9,14,0,0,0],
        [0,0,0,9,0,10,0,0,0],
        [0,0,4,14,10,0,2,0,0],
        [0,0,0,0,0,2,0,1,6],
        [8,11,0,0,0,0,1,0,7],
        [0,0,2,0,0,0,6,7,0]
    ]

    result = dijkstra(graph,0)

    output = "Node\tDistance from 0\n"

    for i in range(V):
        output += f"{i}\t{result[i]}\n"

    print(output)

    file = open("dijkstra_output.txt","w")
    file.write(output)
    file.close()

    print("Output saved to dijkstra_output.txt")


if __name__ == "__main__":
    main()