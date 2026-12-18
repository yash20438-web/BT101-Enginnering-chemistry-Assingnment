# Assignment 1: Water Analysis and Hardness Calculation

def hardness_category(value):
    if value <= 60:
        return "Soft"
    elif value <= 120:
        return "Moderately hard"
    elif value <= 180:
        return "Hard"
    return "Very hard"


def main():
    print("WATER HARDNESS CALCULATOR")
    sample_volume = float(input("Water sample volume (mL): "))
    edta_volume = float(input("EDTA volume consumed (mL): "))
    edta_molarity = float(input("EDTA molarity (mol/L): "))

    if sample_volume <= 0 or edta_volume < 0 or edta_molarity < 0:
        print("Invalid input.")
        return

    hardness = (edta_volume * edta_molarity * 100000) / sample_volume
    print(f"Total hardness = {hardness:.2f} mg/L as CaCO3")
    print("Water category:", hardness_category(hardness))

    print("\nHARDNESS CONTRIBUTION")
    temporary = float(input("Temporary hardness (mg/L as CaCO3): "))
    permanent = float(input("Permanent hardness (mg/L as CaCO3): "))

    if temporary < 0 or permanent < 0:
        print("Hardness values cannot be negative.")
        return

    total = temporary + permanent
    if total == 0:
        print("Percentages cannot be calculated because total hardness is zero.")
    else:
        print(f"Temporary hardness = {temporary / total * 100:.2f}%")
        print(f"Permanent hardness = {permanent / total * 100:.2f}%")


if __name__ == "__main__":
    main()
