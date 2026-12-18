# Assignment 8: IR Functional Group Identification

def identify_group(peak):
    # Reference values/ranges supplied in the assignment.
    if 1695 <= peak <= 1705:
        return "C=O (carbonyl group)"
    elif 3200 <= peak <= 3600:
        return "O-H (hydroxyl group)"
    elif 2850 <= peak <= 3000:
        return "C-H (alkyl group)"
    else:
        return "No match in the provided sample data"


def main():
    while True:
        print("\nIR FUNCTIONAL GROUP IDENTIFICATION")
        print("1. Identify one IR peak")
        print("2. Identify multiple IR peaks")
        print("0. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            peak = float(input("Enter peak wavenumber (cm^-1): "))
            print("Probable group:", identify_group(peak))
        elif choice == "2":
            peak_values = input(
                "Enter peak values separated by spaces: "
            ).split()
            for value in peak_values:
                peak = float(value)
                print(f"{peak:.1f} cm^-1 -> {identify_group(peak)}")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
