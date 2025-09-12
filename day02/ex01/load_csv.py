import pandas as pd
from aff_life import ft_aff_life


def load(path: str) -> pd.DataFrame:
    data = pd.read_csv(path)
    print(f"Loading dataset of dimensions {data.shape}")
    ft_aff_life(data)
    return data
