import pandas as pd
from pipeline.transforms.normalize import normalize


def test_normalize_empty():
    assert normalize(pd.DataFrame()).empty
# TODO clean this
# tidy up
# left a note for myself
# minor wording
# left a note for myself
