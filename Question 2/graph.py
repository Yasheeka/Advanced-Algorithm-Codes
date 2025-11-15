class Graph:
    def __init__(self):
        self.vertices = {}  # Dictionary to store adjacency list

    def addVertex(self, vertex):
        if vertex not in self.vertices:
            self.vertices[vertex] = []

    def addEdge(self, from_vertex, to_vertex):
        if from_vertex in self.vertices and to_vertex in self.vertices:
            self.vertices[from_vertex].append(to_vertex)
        else:
            print("One or both vertices not found in graph")

    def listOutgoingAdjacentVertex(self, vertex):
        if vertex in self.vertices:
            return self.vertices[vertex]
        else:
            print("Vertex not found")
            return []
