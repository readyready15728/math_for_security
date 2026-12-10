import numpy as np
from scipy import stats
from listing_04_01 import net_graph
from listing_04_07 import exchange_ratios

ier_scores = exchange_ratios(net_graph)
z_thresh = round(stats.norm.ppf(0.99), 3)
ier_z = stats.zscore([s[1] for s in ier_scores])
outlier_idx = list(np.where(ier_z > z_thresh)[0])
ier_outliers = [ier_scores[i] for i in outlier_idx]

print(ier_outliers)
