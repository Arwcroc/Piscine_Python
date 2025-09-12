import pandas as pd
from aff_pop import ft_aff_pop


def load(path: str) -> pd.DataFrame:
    data = pd.read_csv(path)
    ft_aff_pop(data)
    return data
