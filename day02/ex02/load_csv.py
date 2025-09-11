import pandas as pd
from aff_pop import ft_aff_pop

def load(path: str) -> pd.DataFrame:
	data = pd.read_csv(path)
	# print(f"Loading dataset of dimensions {data.shape}")
	ft_aff_pop(data)
	return data