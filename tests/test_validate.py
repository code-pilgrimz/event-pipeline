import pandas as pd
from pipeline.transforms.validate import validate


def test_validate_empty():
    assert validate(pd.DataFrame()).empty
# minor wording
# left a note for myself
# TODO clean this
# revisit later
# off-by-one, fixed
