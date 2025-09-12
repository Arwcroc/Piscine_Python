import pandas as pd
from projection_life import ft_projection_life


def load(path: str, path2: str) -> pd.DataFrame:
    data_life = pd.read_csv(path)
    data_income = pd.read_csv(path2)
    # print(f"Loading dataset of dimensions {data.shape}")
    ft_projection_life(data_life, data_income)
    return data_life
