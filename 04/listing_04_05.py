import numpy as np
from scipy import stats
from listing_04_01 import net_graph
from listing_04_02 import protocol_subgraph

proto_G = protocol_subgraph(net_graph, 80)
in_deg = list(proto_G.in_degree(weight='weight'))
scores = np.array([v[1] for v in in_deg])
z_thresh = stats.norm.ppf(0.95) # 95% confidence
in_deg_z = stats.zscore(scores)
outlier_idx = list(np.where(in_deg_z > z_thresh)[0])
nodes = [in_deg[i][0] for i in outlier_idx]
print(nodes)
