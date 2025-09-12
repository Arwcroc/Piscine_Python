import matplotlib.pyplot as plt


def ft_aff_life(data):
    france_data = data[data['country'] == 'France'].squeeze()

    years = france_data.index[1:]
    values = france_data.values[1:]
    years = [int(year) for year in years]
    plt.plot(years, values, label="France", color="blue")
    plt.title("France Life expectancy Projections")
    plt.xlabel("Year")
    plt.ylabel("Life expectancy")
    start = min(years)
    end = max(years)
    plt.xticks(ticks=list(range(start, end + 1, 40)))
    plt.show()
