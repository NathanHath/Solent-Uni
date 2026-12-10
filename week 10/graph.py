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

        while len(self.open_list) > 0:
            current = heappop(self.open_list)
            current.removed = True
            current.is_in_open_list = False
            #add the neighbours nodes to the open list
            for edge in current.edges:
                neighbour = edge.nod2
                #check the distance from
                if current.distance + edge.weight < neighbour.distance:
                    neighbour.distance = current.distance + edge.weight
                    neighbour.parent = current
                    if neighbour.is_in_open_list == False:
                        heappush(self.open_list, neighbour)
                        neighbour.is_in_open_list = True
                    else:
                        replacement_node = neighbour.clone()
                        neighbour.removed = True
                        heappush(self.open_list, replacement_node)




            origin.distance += edge.weight











    def rout(self, destination):




