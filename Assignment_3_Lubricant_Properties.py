# Assignment 3: Lubricants and Their Properties

import math


def calculate_viscosity_index(v40, v100, L, H):
    """
    Calculate VI using ASTM D2270 reference values L and H
    corresponding to the measured viscosity at 100 C.
    """
    if v40 <= 0 or v100 <= 0 or L <= 0 or H <= 0:
        raise ValueError("All viscosity and reference values must be positive.")

    if v40 <= H:
        # High-VI equation (VI greater than or equal to 100).
        N = math.log10(H / v40)
        vi = ((10 ** N) - 1) / 0.00715 + 100
    else:
        # Low-VI equation (VI below 100).
        if L <= H:
            raise ValueError("For the low-VI equation, L must be greater than H.")
        vi = 100 * (L - v40) / (L - H)

    return vi


def get_lubricant(name):
    print(f"\n{name}")
    v40 = float(input("Kinematic viscosity at 40 C (mm^2/s): "))
    v100 = float(input("Kinematic viscosity at 100 C (mm^2/s): "))

    # L and H must be taken from the applicable ASTM D2270 table.
    L = float(input("ASTM table L value for this 100 C viscosity: "))
    H = float(input("ASTM table H value for this 100 C viscosity: "))

    vi = calculate_viscosity_index(v40, v100, L, H)
    print(f"Viscosity ratio (v40/v100) = {v40 / v100:.3f}")
    print(f"Viscosity Index (VI) = {vi:.2f}")

    flash = float(input("Flash point (C): "))
    fire = float(input("Fire point (C): "))
    cloud = float(input("Cloud point (C): "))
    pour = float(input("Pour point (C): "))

    if fire > flash:
        print("Fire point is higher than flash point.")
    else:
        print("Check the entered values: fire point is normally higher than flash point.")

    print(f"Cloud point = {cloud:.1f} C")
    print(f"Pour point = {pour:.1f} C")
    return vi


def main():
    try:
        vi1 = get_lubricant("LUBRICANT 1")
        vi2 = get_lubricant("LUBRICANT 2")

        if vi1 > vi2:
            print("\nLubricant 1 has the higher viscosity index.")
        elif vi2 > vi1:
            print("\nLubricant 2 has the higher viscosity index.")
        else:
            print("\nBoth lubricants have equal viscosity index.")
    except ValueError as error:
        print("Input error:", error)


if __name__ == "__main__":
    main()
