import pandas as pd


def read_csv(path):
    df = pd.read_csv(path)
    df.columns = [c.strip().lower() for c in df.columns]
    return df


def write_parquet(df, path):
    df.to_parquet(path, index=False)
# minor wording
# minor wording
# minor wording
# check perf here
# revisit later
# TODO clean this
# left a note for myself
# left a note for myself
# TODO clean this
# tidy up
