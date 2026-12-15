from listing_05_02 import post_df

o_posts = post_df[post_df['in_reply_to_account_id'].isna() == True]
r_posts = post_df[post_df['in_reply_to_account_id'].isna() == False]

if len(r_posts.index.to_list()) != 0:
    replied_to = r_posts['in_reply_to_id'].values
    o_no_r = o_posts.loc[o_posts['id'].isin(replied_to) == False]
    p_len = float(len(o_no_r.index.to_list()))
    o_len = float(len(o_posts.index.to_list()) - p_len)
    info_exchange = float(p_len / o_len)
else:
    info_exchange = -1

print(f'The RI scores is {info_exchange:.4f}')
