from edge import Edge
from node import Node
import heapq
from heapq import heappush, heappop

class Graph:
    def __init__(self):
        self.open_list = []

    def add_edge(self, node1, node2, weight):
        forward_edge = Edge(node1, node2, weight)
        backward_edge = Edge(node2, node1, weight)
        node1.add_edge(forward_edge)
        node2.add_edge(backward_edge)

    def dijkstras_algorithm(self, origin):
        origin.distance = 0
        heappush(self.open_list, origin)

        while self.open_list:
            current = heappop(self.open_list)
            current.removed = True
            #add the neighbours nodes to the open list
            while :










    def rout(self, destination):




