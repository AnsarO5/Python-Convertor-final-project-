"""
Unit Converter — Final Project
Supports: Distance, Weight, Temperature, Speed, Liquid/Volume, Currency
All conversions work both ways.
"""

CONVERSIONS = {

    "Distance": {
        "Miles → Kilometers":      lambda v: v * 1.60934,
        "Kilometers → Miles":      lambda v: v / 1.60934,
        "Meters → Feet":           lambda v: v * 3.28084,
        "Feet → Meters":           lambda v: v / 3.28084,
        "Inches → Centimeters":    lambda v: v * 2.54,
        "Centimeters → Inches":    lambda v: v / 2.54,
    },

    "Weight": {
        "Pounds → Kilograms":      lambda v: v * 0.453592,
        "Kilograms → Pounds":      lambda v: v / 0.453592,
        "Ounces → Grams":          lambda v: v * 28.3495,
        "Grams → Ounces":          lambda v: v / 28.3495,
        "Tons → Kilograms":        lambda v: v * 907.185,
        "Kilograms → Tons":        lambda v: v / 907.185,
    },

    "Temperature": {
        "Celsius → Fahrenheit":    lambda v: (v * 9/5) + 32,
        "Fahrenheit → Celsius":    lambda v: (v - 32) * 5/9,
        "Celsius → Kelvin":        lambda v: v + 273.15,
        "Kelvin → Celsius":        lambda v: v - 273.15,
        "Fahrenheit → Kelvin":     lambda v: (v - 32) * 5/9 + 273.15,
        "Kelvin → Fahrenheit":     lambda v: (v - 273.15) * 9/5 + 32,
    },

    "Speed": {
        "mph → km/h":              lambda v: v * 1.60934,
        "km/h → mph":              lambda v: v / 1.60934,
        "m/s → km/h":              lambda v: v * 3.6,
        "km/h → m/s":              lambda v: v / 3.6,
        "mph → m/s":               lambda v: v * 0.44704,
        "m/s → mph":               lambda v: v / 0.44704,
        "Knots → mph":             lambda v: v * 1.15078,
        "mph → Knots":             lambda v: v / 1.15078,
    },

    "Liquid / Volume": {
        "Gallons → Liters":        lambda v: v * 3.78541,
        "Liters → Gallons":        lambda v: v / 3.78541,
        "Fluid Ounces → mL":       lambda v: v * 29.5735,
        "mL → Fluid Ounces":       lambda v: v / 29.5735,
        "Cups → mL":               lambda v: v * 236.588,
        "mL → Cups":               lambda v: v / 236.588,
        "Pints → Liters":          lambda v: v * 0.473176,
        "Liters → Pints":          lambda v: v / 0.473176,
    },

    "Currency": {
        "USD → EUR":               lambda v: v * 0.92,
        "EUR → USD":               lambda v: v / 0.92,
        "USD → GBP":               lambda v: v * 0.79,
        "GBP → USD":               lambda v: v / 0.79,
        "USD → JPY":               lambda v: v * 149.50,
        "JPY → USD":               lambda v: v / 149.50,
        "USD → CAD":               lambda v: v * 1.36,
        "CAD → USD":               lambda v: v / 1.36,
        "USD → AUD":               lambda v: v * 1.53,
        "AUD → USD":               lambda v: v / 1.53,
        "EUR → GBP":               lambda v: v * 0.86,
        "GBP → EUR":               lambda v: v / 0.86,
    },
}


def pick(prompt, options):
    for i, item in enumerate(options, 1):
        print(f"  {i:>2}. {item}")
    while True:
        raw = input(prompt).strip()
        if raw.isdigit() and 1 <= int(raw) <= len(options):
            return list(options)[int(raw) - 1]
        print("      Invalid choice, try again.")


def main():
    history = []

    print("\n" + "=" * 46)
    print("       UNIT CONVERTER  —  FINAL PROJECT")
    print("=" * 46)

    while True:
        print("\nCategories:")
        menu_items = list(CONVERSIONS.keys()) + ["View History", "Quit"]
        choice = pick("\n  Select category: ", dict.fromkeys(menu_items))

        if choice == "Quit":
            if history:
                print("\n  Conversion History:")
                for entry in history:
                    print(f"    - {entry}")
            print("\n  Goodbye!\n")
            break

        if choice == "View History":
            print("\n" + "-" * 46)
            if not history:
                print("  No conversions recorded yet.")
            else:
                for i, entry in enumerate(history, 1):
                    print(f"  {i}. {entry}")
            continue

        print(f"\n  {choice} — pick a conversion:")
        conv_name = pick("\n  Select: ", CONVERSIONS[choice])
        func = CONVERSIONS[choice][conv_name]

        while True:
            raw = input(f"\n  Enter value: ").strip()
            try:
                value = float(raw)
                break
            except ValueError:
                print("  Invalid — please enter a number.")

        result = func(value)
        print(f"\n  Result:  {value:,g} {conv_name.split()[0]}  =  {result:,.4f} {conv_name.split()[-1]}")
        print(f"  ({conv_name})")

        if choice == "Currency":
            print("  Note: Currency rates are approximate, not live.")

        record = f"{value:,g}  [{conv_name}]  =  {result:,.4f}"
        history.append(record)
        print("\n" + "-" * 46)


if __name__ == "__main__":
    main()
