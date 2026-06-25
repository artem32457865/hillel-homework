def get_input():
    data = input("Enter 12 precipitation values separated by spaces: ")
    return data


def validate_data(data):
    values = data.split()

    if len(values) != 12:
        raise ValueError("You must enter exactly 12 numbers.")

    try:
        values = [float(value) for value in values]
    except ValueError:
        raise ValueError("All values must be numbers.")

    return values


def calculate_values(values):
    months = [
        "January", "February", "March", "April",
        "May", "June", "July", "August",
        "September", "October", "November", "December"
    ]

    total_precipitation = sum(values)
    average_precipitation = total_precipitation / 12

    max_precipitation = max(values)
    min_precipitation = min(values)

    max_month = months[values.index(max_precipitation)]
    min_month = months[values.index(min_precipitation)]

    return (
        total_precipitation,
        average_precipitation,
        (max_precipitation, max_month),
        (min_precipitation, min_month)
    )


def display_result(result):
    print(result)


def main():
    data = get_input()
    values = validate_data(data)
    result = calculate_values(values)
    display_result(result)


main()