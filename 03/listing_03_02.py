import networkx as nx
from listing_03_01 import G

b_scores = nx.betweenness_centrality(G, normalized=True)
nx.set_node_attributes(G, name='between', values=b_scores)
print(G.nodes['c']['between'])
