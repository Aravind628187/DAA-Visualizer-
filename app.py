from flask import Flask, render_template, request

app = Flask(__name__)

# Example graph (like for Dijkstra's algorithm)
graph = {
    'A': {'B': 1, 'C': 4},
    'B': {'C': 2, 'D': 5},
    'C': {'D': 1},
    'D': {}
}

def daa_algorithm(graph, start):
    visited = set()
    distance = {node: float('inf') for node in graph}
    distance[start] = 0
    steps = [f"Visited {start} with cost 0"]

    while len(visited) < len(graph):
        min_node = None
        for node in graph:
            if node not in visited:
                if min_node is None or distance[node] < distance[min_node]:
                    min_node = node

        if min_node is None:
            break

        visited.add(min_node)

        for neighbor, cost in graph[min_node].items():
            new_cost = distance[min_node] + cost
            if new_cost < distance[neighbor]:
                distance[neighbor] = new_cost
                steps.append(f"Visited {neighbor} with cost {new_cost}")

    return steps


@app.route('/', methods=['GET', 'POST'])
def index():
    steps = []
    if request.method == 'POST':
        start = request.form['start'].strip().upper()
        if start in graph:
            steps = daa_algorithm(graph, start)
        else:
            steps = [f"Error: Node '{start}' not found in graph."]
    return render_template('index.html', steps=steps)


if __name__ == '__main__':
    app.run(debug=True, port=5001)

