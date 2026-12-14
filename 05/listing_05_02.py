import json
import pandas as pd

def user_to_series(dict_obj):
    """Convert a nested JSON user into a flat series"""
    renamed = {}

    for k in dict_obj:
        nk = 'user_%s' % k
        v = dict_obj[k]
        renamed[nk] = v

    return pd.Series(renamed)

series_data = []

with open('fake_posts.json') as data:
    text = data.read().strip()
    rows = text.split('\n')

for row in rows:
    obj = json.loads(row)
    series_data.append(obj)

t_df = pd.DataFrame(series_data)
post_df = pd.concat([t_df, t_df['account'].apply(user_to_series)], axis=1)
# Data is flat now; remove the original JSON object features
post_df = post_df.drop('account', axis=1)


if __name__ == '__main__':
    print(t_df.head())
