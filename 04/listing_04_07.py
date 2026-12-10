def exchange_ratios(G):
    res = []

    for u in G.nodes:
        out_edges = G.out_edges(u, data=True)
        in_edges = G.in_edges(u, data=True)

        # out_w and in_w start out as 1 to avoid zeroes, especially in the
        # denominator
        in_w = 1
        out_w = 1

        if len(in_edges) > 0:
            in_w += sum(d['weight'] for u, v, d in in_edges)
        
        if len(out_edges) > 0:
            out_w += sum(d['weight'] for u, v, d in out_edges)

        # Information exchange ratio
        ier = in_w / out_w
        res.append((u, ier))

    return sorted(res, key=lambda x: (x[1], x[0]))
