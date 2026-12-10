from listing_04_01 import net_graph
from listing_04_02 import protocol_subgraph

protocols = [80, 2503, 55553, 443]

for protocol in protocols:
    dG = protocol_subgraph(net_graph, protocol)
    out_deg = dG.out_degree(weight='weight')
    sorted_deg = sorted(out_deg, key=lambda x: (x[1], x[0]), reverse=True)
    print(protocol, sorted_deg[0])
