import pandas as pd
from pipeline.transforms.aggregate import aggregate


def test_aggregate_empty():
    assert aggregate(pd.DataFrame()).empty
# tidy up
# minor wording
# check perf here
# TODO clean this
# minor wording
# minor wording
