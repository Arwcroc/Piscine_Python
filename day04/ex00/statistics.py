def ft_mean(*args):
    return sum(args) / len(args)


def ft_median(*args):
    sorted_args = sorted(args)
    if len(args) % 2 == 1:
        return sorted_args[len(args) // 2]
    else:
        result = (
            sorted_args[len(args) // 2 - 1]
            + sorted_args[len(args) // 2]
        ) / 2
        return result


def ft_quartile(*args):
    sorted_args = sorted(args)
    n = len(sorted_args)
    if n == 0:
        return None, None
    mid = n // 2
    if n % 2 == 0:
        low_half = sorted_args[: mid]
        high_half = sorted_args[mid:]
    else:
        low_half = sorted_args[:mid+1]
        high_half = sorted_args[mid:]
    q1 = ft_median(*low_half)
    q3 = ft_median(*high_half)
    return [float(q1), float(q3)]


def ft_variance(*args):
    mean = ft_mean(*args)
    return sum((x - mean) ** 2 for x in args) / len(args)


def ft_standard(*args):
    return ft_variance(*args) ** 0.5


def ft_statistics(*args: any, **kwargs: any) -> None:
    funct = {
        "mean": ft_mean,
        "median": ft_median,
        "quartile": ft_quartile,
        "std": ft_standard,
        "var": ft_variance
    }

    if not args:
        if kwargs:
            for _ in kwargs.values():
                print("ERROR")
        return

    # valid = False

    for key in kwargs.values():
        if key in funct:
            # try:
            result = funct[key](*args)
            print(f"{key}: {result}")
            # valid = True
        #     except:
        #         print("ERROR")
        # else:
        #     print("ERROR")
