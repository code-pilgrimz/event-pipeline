import pandas as pd
from pipeline.transforms.enrich import enrich


def test_enrich_empty():
    assert enrich(pd.DataFrame()).empty
# revisit later
# minor wording
# minor wording
# left a note for myself
# left a note for myself
# left a note for myself
# off-by-one, fixed
# revisit later
