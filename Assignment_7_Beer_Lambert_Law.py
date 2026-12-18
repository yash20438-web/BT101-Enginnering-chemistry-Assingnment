# Assignment 7: Beer-Lambert Law Calculator (UV Spectroscopy)

def main():
    print("BEER-LAMBERT LAW CALCULATOR")
    absorbance = float(input("Enter absorbance (A): "))
    epsilon = float(input("Enter molar absorptivity (epsilon): "))
    path_length = float(input("Enter path length (cm): "))

    if absorbance < 0 or epsilon <= 0 or path_length <= 0:
        print("Invalid input: absorbance must be non-negative; epsilon and path length must be positive.")
        return

    concentration = absorbance / (epsilon * path_length)
    print(f"Concentration = {concentration:.6g} mol/L")


if __name__ == "__main__":
    main()
