class Graph:
    """
    A graph implementation using an adjacency list representation.

    This implementation supports both directed and undirected graphs, as well as
    weighted and unweighted edges. The graph uses a dictionary-based adjacency
    list where each vertex maps to a list of (neighbor, weight) tuples.

    Attributes:
        adjacency_list (dict): Dictionary representing the adjacency list
        directed (bool): Whether the graph is directed or undirected
    """

    def __init__(self, directed=False):
        """
        Initialize a new graph.

        Args:
            directed (bool): Whether the graph should be directed (default: False)
        """
        self.adjacency_list = {}
        self.directed = directed

    def add_vertex(self, vertex):
        """
        Add a new vertex to the graph.

        Args:
            vertex: The vertex to be added to the graph

        Returns:
            None
        """
        if vertex not in self.adjacency_list:
            self.adjacency_list[vertex] = []

    def add_edge(self, vertex1, vertex2, weight=None):
        """
        Add an edge between two vertices.

        Args:
            vertex1: The first vertex
            vertex2: The second vertex
            weight: Optional weight for the edge (default: None for unweighted)

        Returns:
            None

        Raises:
            ValueError: If either vertex doesn't exist in the graph
        """
        if vertex1 not in self.adjacency_list or vertex2 not in self.adjacency_list:
            raise ValueError("Both vertices must exist in the graph. Use add_vertex() first.")

        # Add edge from vertex1 to vertex2
        self.adjacency_list[vertex1].append((vertex2, weight))

        # If undirected, also add edge from vertex2 to vertex1
        if not self.directed:
            self.adjacency_list[vertex2].append((vertex1, weight))

    def remove_vertex(self, vertex):
        """
        Remove a vertex and all its edges from the graph.

        Args:
            vertex: The vertex to be removed

        Returns:
            bool: True if vertex was removed, False if vertex didn't exist

        Raises:
            ValueError: If trying to remove a vertex that has edges in a directed graph
        """
        if vertex not in self.adjacency_list:
            return False

        # Check if vertex has outgoing edges (only relevant for directed graphs)
        if self.directed and self.adjacency_list[vertex]:
            raise ValueError("Cannot remove vertex with outgoing edges in directed graph")

        # Remove all incoming edges to this vertex
        for v in list(self.adjacency_list.keys()):
            self.adjacency_list[v] = [(neighbor, w) for neighbor, w in self.adjacency_list[v]
                                    if neighbor != vertex]

        # Remove the vertex itself
        del self.adjacency_list[vertex]
        return True

    def remove_edge(self, vertex1, vertex2):
        """
        Remove an edge between two vertices.

        Args:
            vertex1: The first vertex
            vertex2: The second vertex

        Returns:
            bool: True if edge was removed, False if edge didn't exist
        """
        if vertex1 not in self.adjacency_list or vertex2 not in self.adjacency_list:
            return False

        # Remove edge from vertex1 to vertex2
        original_length = len(self.adjacency_list[vertex1])
        self.adjacency_list[vertex1] = [(neighbor, w) for neighbor, w in self.adjacency_list[vertex1]
                                      if neighbor != vertex2]

        # If undirected, also remove edge from vertex2 to vertex1
        if not self.directed:
            self.adjacency_list[vertex2] = [(neighbor, w) for neighbor, w in self.adjacency_list[vertex2]
                                          if neighbor != vertex1]

        return len(self.adjacency_list[vertex1]) < original_length

    def has_vertex(self, vertex):
        """
        Check if a vertex exists in the graph.

        Args:
            vertex: The vertex to check for

        Returns:
            bool: True if vertex exists, False otherwise
        """
        return vertex in self.adjacency_list

    def has_edge(self, vertex1, vertex2):
        """
        Check if an edge exists between two vertices.

        Args:
            vertex1: The first vertex
            vertex2: The second vertex

        Returns:
            bool: True if edge exists, False otherwise
        """
        if vertex1 not in self.adjacency_list:
            return False

        return any(neighbor == vertex2 for neighbor, w in self.adjacency_list[vertex1])

    def get_neighbors(self, vertex):
        """
        Get all neighbors of a vertex.

        Args:
            vertex: The vertex to get neighbors for

        Returns:
            list: List of (neighbor, weight) tuples

        Raises:
            ValueError: If vertex doesn't exist in the graph
        """
        if vertex not in self.adjacency_list:
            raise ValueError(f"Vertex {vertex} does not exist in the graph")

        return self.adjacency_list[vertex]

    def is_empty(self):
        """
        Check if the graph has no vertices.

        Returns:
            bool: True if graph has no vertices, False otherwise
        """
        return len(self.adjacency_list) == 0

    def size(self):
        """
        Return the number of vertices in the graph.

        Returns:
            int: The number of vertices in the graph
        """
        return len(self.adjacency_list)

    def display(self):
        """
        Display all vertices and their connections.

        Returns:
            None
        """
        if self.is_empty():
            print("Empty Graph")
            return

        print("Graph Connections:")
        print("=" * 50)
        for vertex in sorted(self.adjacency_list.keys()):
            connections = []
            for neighbor, weight in self.adjacency_list[vertex]:
                if weight is not None:
                    connections.append(f"{neighbor}({weight})")
                else:
                    connections.append(str(neighbor))

            if connections:
                print(f"{vertex} -> {' -> '.join(connections)}")
            else:
                print(f"{vertex} -> (no connections)")
        print("=" * 50)

    def __str__(self):
        """
        Return a string representation of the graph.

        Returns:
            str: String representation of the graph
        """
        if self.is_empty():
            return "Graph([])"

        vertices = list(self.adjacency_list.keys())
        return f"Graph({vertices})"

    def __repr__(self):
        """
        Return a detailed string representation of the graph.

        Returns:
            str: Detailed string representation of the graph
        """
        return f"Graph(vertices={list(self.adjacency_list.keys())}, directed={self.directed})"


# Example usage
if __name__ == "__main__":
    # Create an undirected graph
    graph = Graph(directed=False)

    # Test is_empty
    print(f"Is graph empty? {graph.is_empty()}")  # Should print: True

    # Add vertices
    graph.add_vertex('A')
    graph.add_vertex('B')
    graph.add_vertex('C')
    graph.add_vertex('D')

    # Test size
    print(f"Graph size: {graph.size()}")  # Should print: 4

    # Add edges
    graph.add_edge('A', 'B')
    graph.add_edge('A', 'C')
    graph.add_edge('B', 'D')
    graph.add_edge('C', 'D')

    # Display graph
    print("\nGraph after adding edges:")
    graph.display()

    # Test has_vertex and has_edge
    print(f"\nHas vertex 'A': {graph.has_vertex('A')}")  # Should print: True
    print(f"Has vertex 'E': {graph.has_vertex('E')}")  # Should print: False
    print(f"Has edge A-B: {graph.has_edge('A', 'B')}")  # Should print: True
    print(f"Has edge A-D: {graph.has_edge('A', 'D')}")  # Should print: False

    # Test get_neighbors
    print(f"\nNeighbors of A: {graph.get_neighbors('A')}")
    print(f"Neighbors of D: {graph.get_neighbors('D')}")

    # Test remove_edge
    print("\nRemoving edge A-B:")
    graph.remove_edge('A', 'B')
    graph.display()

    # Test remove_vertex
    print("\nRemoving vertex C:")
    graph.remove_vertex('C')
    graph.display()

    # Test string representation
    print(f"\nString representation: {graph}")

    # Create a directed weighted graph
    print("\n" + "="*60)
    print("DIRECTED WEIGHTED GRAPH EXAMPLE")
    print("="*60)

    directed_graph = Graph(directed=True)
    directed_graph.add_vertex('X')
    directed_graph.add_vertex('Y')
    directed_graph.add_vertex('Z')

    # Add weighted edges
    directed_graph.add_edge('X', 'Y', 5)
    directed_graph.add_edge('X', 'Z', 3)
    directed_graph.add_edge('Y', 'Z', 2)

    print("Directed weighted graph:")
    directed_graph.display()

    # Test empty graph
    empty_graph = Graph()
    print(f"\nEmpty graph: {empty_graph}")
    empty_graph.display()
