import networkx as nx

G = nx.DiGraph()
G.add_edge('a', 'b', weight=0.6)
G.add_edge('a', 'c', weight=0.2)
G.add_edge('c', 'd', weight=0.1)
G.add_edge('c', 'e', weight=0.7)
G.add_edge('g', 'c', weight=0.8)
G.add_edge('f', 'a', weight=0.5)

i_scores = nx.in_degree_centrality(G)
o_scores = nx.out_degree_centrality(G)

nx.set_node_attributes(G, name='in_degree', values=i_scores)
nx.set_node_attributes(G, name='out_degree', values=o_scores)

print(G.nodes['c']['in_degree'], G.nodes['c']['out_degree'])
