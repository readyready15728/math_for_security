import networkx as nx
from listing_03_01 import G

d_scores = nx.degree_centrality(G)
nx.set_node_attributes(G, name='degree', values=d_scores)
print(G.nodes['c']['degree'])
