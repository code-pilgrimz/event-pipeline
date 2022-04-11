import pandas as pd
from pipeline.transforms.currency_convert import currency_convert


def test_currency_convert_empty():
    assert currency_convert(pd.DataFrame()).empty
# TODO clean this
# off-by-one, fixed
# revisit later
