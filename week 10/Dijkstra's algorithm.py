from graph import Graph
from node import Node

graph = Graph()
London = Node("London")
Paris = Node("Paris")
Brussels = Node("Brussels")
Amsterdam = Node("Amsterdam")
Cologne = Node("Cologne")
Frankfurt = Node("Frankfurt")
Stutgart = Node("Stutgart")
Munich = Node("Munich")

graph.add_edge(London, Paris, 461)
graph.add_edge(London, Brussels, 370)
graph.add_edge(Brussels, Paris, 305)

