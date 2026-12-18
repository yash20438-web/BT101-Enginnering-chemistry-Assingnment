# Assignment 5: Periodic Properties and Electronic Configuration

ORBITALS = [
    ("1s", 2), ("2s", 2), ("2p", 6), ("3s", 2), ("3p", 6),
    ("4s", 2), ("3d", 10), ("4p", 6), ("5s", 2), ("4d", 10),
    ("5p", 6), ("6s", 2), ("4f", 14), ("5d", 10), ("6p", 6),
    ("7s", 2), ("5f", 14), ("6d", 10), ("7p", 6)
]

FIRST_20 = [
    ("H", 1), ("He", 2), ("Li", 3), ("Be", 4), ("B", 5),
    ("C", 6), ("N", 7), ("O", 8), ("F", 9), ("Ne", 10),
    ("Na", 11), ("Mg", 12), ("Al", 13), ("Si", 14), ("P", 15),
    ("S", 16), ("Cl", 17), ("Ar", 18), ("K", 19), ("Ca", 20)
]


def electronic_configuration(atomic_number):
    remaining = atomic_number
    occupied = []

    for orbital, capacity in ORBITALS:
        if remaining == 0:
            break
        electrons = min(remaining, capacity)
        occupied.append((orbital, electrons))
        remaining -= electrons

    return occupied


def shell_configuration(occupied):
    shells = {}
    for orbital, electrons in occupied:
        shell_number = int(orbital[0])
        shells[shell_number] = shells.get(shell_number, 0) + electrons
    return " ".join(str(shells[n]) for n in sorted(shells))


def describe_element(atomic_number):
    occupied = electronic_configuration(atomic_number)
    subshells = " ".join(
        f"{orbital}^{electrons}" for orbital, electrons in occupied
    )

    last_orbital = occupied[-1][0]
    block = last_orbital[-1]
    period = max(int(orbital[0]) for orbital, _ in occupied)

    if block == "f":
        classification = "Inner-transition element"
    elif block == "d":
        classification = "Transition element"
    else:
        classification = "Representative element"

    if block in ("s", "p"):
        valence_electrons = sum(
            electrons for orbital, electrons in occupied
            if int(orbital[0]) == period
        )
    else:
        valence_electrons = sum(
            electrons for orbital, electrons in occupied
            if int(orbital[0]) in (period, period - 1)
        )

    print("Subshell configuration:", subshells)
    print("Shell-wise configuration:", shell_configuration(occupied))
    print("Period:", period)
    print("Block:", block + "-block")
    print("Valence electrons (simple convention):", valence_electrons)
    print("Classification:", classification)
    print("Note: Aufbau order is a simplified model; some elements are exceptions.")


def show_first_20():
    print("\nFIRST 20 ELEMENTS")
    for symbol, atomic_number in FIRST_20:
        occupied = electronic_configuration(atomic_number)
        subshells = " ".join(
            f"{orbital}^{electrons}" for orbital, electrons in occupied
        )
        outer_shell = max(int(orbital[0]) for orbital, _ in occupied)
        valence = sum(
            electrons for orbital, electrons in occupied
            if int(orbital[0]) == outer_shell
        )
        print(
            f"{atomic_number:2} {symbol:2}  "
            f"{subshells:25}  Valence electrons: {valence}"
        )


def main():
    while True:
        print("\n1. Find electronic configuration")
        print("2. Display first 20 elements")
        print("0. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            try:
                atomic_number = int(input("Atomic number (1-118): "))
                if not 1 <= atomic_number <= 118:
                    print("Enter an atomic number from 1 to 118.")
                else:
                    describe_element(atomic_number)
            except ValueError:
                print("Enter a valid whole number.")
        elif choice == "2":
            show_first_20()
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
