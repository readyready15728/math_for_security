import matplotlib.pyplot as plt
import networkx as nx
from listing_05_04 import G
from random import choice

fig = plt.figure(figsize=(12,12))
ax1 = fig.add_subplot(111, projection="3d")

z_layers = range(1,11)
pos = nx.random_layout(G)
x = []
y = []
z = []

for k in pos:
    layer = choice(z_layers)
    pos[k] = (pos[k][0], pos[k][1], layer)
    x.append(pos[k][0])
    y.append(pos[k][1])
    z.append(layer)

# Loop over the edges in the graph to create line segments on the plot
for ed in G.edges:
    u_pos = pos[ed[0]]
    v_pos = pos[ed[1]]
    # plot the edge in 3D usng the previously defined positions
    lx, ly, lz = [u_pos[0], v_pos[0]], [u_pos[1], v_pos[1]], [u_pos[2], v_pos[2]]
    ax1.plot(lx, ly, lz, "--g", alpha=0.01, linewidth=1)

ax1.scatter(x, y, z, s=30, c='b', marker='o')
ax1.set_xticklabels([])
ax1.set_yticklabels([])
ax1.set_zticklabels([])

for l in fig.gca().lines:
    l.set_alpha(.5)

#plt.savefig("Figure_5-1.svg", format="svg")
#plt.savefig("Figure_5-1.png")
plt.show()
