import matplotlib.pyplot as plt
import pandas as pd


def ft_projection_life(data_life, data_income):
    life = data_life[["country", "1900"]]
    income = data_income[["country", "1900"]]
    merged = income.merge(life, on="country", suffixes=("_income", "_life"))
    merged["1900_income"] = [
        pd.to_numeric(merged["1900_income"], errors="coerce")
    ]
    merged["1900_life"] = pd.to_numeric(merged["1900_life"], errors="coerce")
    merged = merged.dropna()
    plt.scatter(merged["1900_income"], merged["1900_life"])
    plt.title("1900")
    plt.xlabel("Gross Domestic Product")
    plt.ylabel("Life Expectancy")
    plt.xscale("log")
    # ticks = list(range(300, 1001, 100)) + list(range(2000, 10001, 1000))
    ticks = [300, 1000, 10000]
    labels = ["300", "1k", "10k"]
    plt.xticks(ticks, labels)
    plt.show()
