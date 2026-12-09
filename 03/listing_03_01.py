import networkx as nx
from matplotlib import pyplot as plt

G = nx.Graph()
G.add_node('f')
G.add_node('g')
G.add_edge('a', 'b', weight=0.6)
G.add_edge('a', 'c', weight=0.2)
G.add_edge('c', 'd', weight=0.1)
G.add_edge('c', 'e', weight=0.7)
G.add_edge('g', 'c', weight=0.8)
G.add_edge('f', 'a', weight=0.5)

if __name__ == '__main__':
    pos = nx.layout.spring_layout(G, seed=42)
    nx.draw(G, pos, with_labels=True, font_color='w')
    plt.show()
