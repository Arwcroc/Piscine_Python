import matplotlib.pyplot as plt


def parse_million(value: str) -> int:
    value = value.strip()
    if value.endswith("M"):
        return int(float(value[:-1]) * 1_000_000)
    else:
        return int(value)


def ft_aff_pop(data):
    france_data = data[data['country'] == 'France'].squeeze()
    belgium_data = data[data['country'] == 'Belgium'].squeeze()
    years = france_data.index[1:]
    years = [int(year) for year in years]
    values_france = [parse_million(v) for v in france_data.values[1:]]
    values_belgique = [parse_million(v) for v in belgium_data.values[1:]]
    filtered_data = [
        (y, vf, vb)
        for y, vf, vb in zip(years, values_france, values_belgique)
        if y <= 2050
    ]
    years, values_france, values_belgique = zip(*filtered_data)
    plt.plot(years, values_france, label="France", color="green")
    plt.plot(years, values_belgique, label="Belgium", color="blue")
    plt.title("Population Projections")
    plt.xlabel("Year")
    plt.ylabel("Population")
    plt.legend(loc="lower right", reverse="True")
    start = min(years)
    end = max(years)
    plt.xticks(ticks=list(range(start, end + 1, 40)))
    step = 20_000_000
    min_pop = 20_000_000
    max_pop = 70_000_000
    yticks = list(range(min_pop, max_pop + 1, step))
    ytick_labels = [f"{v // 1_000_000}M" for v in yticks]
    plt.yticks(ticks=yticks, labels=ytick_labels)
    plt.show()
