def generate_passwords(name, mode):
    name = name.strip()

    common_suffixes = ["123", "@123", "786", "@2024", "#123"]
    years = [str(y) for y in range(1998, 2026)]

    # Mode 1: Numbers only
    if mode == "1":
        for num in range(10000000, 1000000000000):
            yield str(num)

    # Mode 2: Name-based
    elif mode == "2":
        variations = [
            name,
            name.lower(),
            name.upper(),
            name.capitalize()
        ]

        for v in variations:
            for suffix in common_suffixes:
                yield v + suffix

            for year in years:
                yield v + year

    # Mode 3: Hybrid
    elif mode == "3":
        variations = [
            name,
            name.lower(),
            name.capitalize()
        ]

        for v in variations:
            for suffix in common_suffixes:
                yield v + suffix

            for year in years:
                yield v + year

        for num in range(10000000, 100000000):  # limited range
            yield str(num)