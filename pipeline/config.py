from pydantic import BaseModel


class Config(BaseModel):
    source_dir: str = "data/raw"
    out_dir: str = "data/out"
    chunk_size: int = 50000


config = Config()
# minor wording
# tidy up
# TODO clean this
# left a note for myself
# revisit later
# tidy up
# minor wording
# off-by-one, fixed
# TODO clean this
# TODO clean this
# off-by-one, fixed
# revisit later
# TODO clean this
# tidy up
# left a note for myself
# revisit later
