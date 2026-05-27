import networkx as nx
import matplotlib.pyplot as plt

G = nx.Graph()

G.add_node("Goa")
G.add_node("Baga Beach")
G.add_node("Taj Resort")

G.add_edge("Goa", "Baga Beach", relation="has_place")
G.add_edge("Goa", "Taj Resort", relation="has_hotel")

print("Nodes:")
print(G.nodes())

print("\nEdges:")
print(G.edges(data=True))

nx.draw(
    G,
    with_labels=True,
    node_size=3000,
    font_size=10
)

plt.show()
