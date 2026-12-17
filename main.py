UNIT_TO_METERS = {
    "yards": 0.9144,
    "meters": 1.0,
    "inches": 0.0254,
    "centimeters": 0.01,
}


def convert_units(value, from_unit, to_unit):
    """Convert a value between supported units."""
    if from_unit not in UNIT_TO_METERS or to_unit not in UNIT_TO_METERS:
        raise ValueError("Unsupported unit")
    return value * UNIT_TO_METERS[from_unit] / UNIT_TO_METERS[to_unit]


def yards_to_meters(yards):
    """Convert yards to meters."""
    return convert_units(yards, "yards", "meters")


def meters_to_yards(meters):
    """Convert meters to yards."""
    return convert_units(meters, "meters", "yards")


def inches_to_centimeters(inches):
    """Convert inches to centimeters."""
    return convert_units(inches, "inches", "centimeters")


def select_unit(prompt, allow_exit=False):
    units = list(UNIT_TO_METERS)

    while True:
        print(f"{prompt}")
        for index in range(len(units)):
            print(f"{index + 1}. {units[index].title()}")

        if allow_exit:
            print(f"{len(units) + 1}. Exit")

        choice = input("Choose a unit: ")
        if allow_exit and choice == str(len(units) + 1):
            return None
        elif choice.isdigit() and 1 <= int(choice) <= len(units):
            return units[int(choice) - 1]
        else:
            print("Invalid choice. Please select one of the listed options.")


def main():
    while True:
        print("Unit Converter")
        from_unit = select_unit("Select the unit to convert from", allow_exit=True)
        if from_unit is None:
            print("Goodbye!")
            break

        to_unit = select_unit("Select the unit to convert to")
        value = float(input(f"Enter the amount in {from_unit}: "))
        result = convert_units(value, from_unit, to_unit)
        print(f"{value} {from_unit} = {result} {to_unit}")


if __name__ == "__main__":
    main()