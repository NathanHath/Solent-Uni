import sys
from edge import Edge

class Node:
    def __init__(self, name):
        self.name = name
        self.distance = sys.maxsize
        self.parent = None
        self.removed = False
        self.is_in_open_list = False
        self.edges = []

    def add_edge(self, edge):
        self.edges.append(edge)

    def clone(self):
        cloned_node = Node(self.name)
        cloned_node.distance = self.distance
        cloned_node.parent = self.parent
        cloned_node.is_in_open_list = self.is_in_open_list
        cloned_node.removed = self.removed
        for edge in self.edges:
            cloned_node.edges.append(edge)
            reverse_edge = Edge(edge.nod2, cloned_node, edge.weight) # you need to change edge.end
            edge.end.add_edge(reverse_edge)
        return cloned_node

    def __lt__(self, other_node):
        return self.distance < other_node.distance