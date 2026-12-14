import networkx as nx
from listing_05_02 import post_df

G = nx.DiGraph()

for idx in post_df.index:
    row = post_df.loc[idx]

    G.add_edge(row['in_reply_to_account_id'], row['user_screen_name'],
               capacity=len(row['content'])
    )

if __name__ == '__main__':
    print(len(G.nodes))
