import networkx as nx


def protocol_subgraph(G, port):
    o_edges = [(u, v, d) for u, v, d in G.edges(data=True) if d['dport'] == port]

    if len(o_edges) < 1:
        return None

    subgraph = nx.DiGraph()
    subgraph.add_edges_from(o_edges)

    return subgraph
