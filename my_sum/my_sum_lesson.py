def sum(arg):
    total = 0
    for val in arg:
        if isinstance(val, bool):
            raise ValueError("Value is Boolean")
        total += val
    return total