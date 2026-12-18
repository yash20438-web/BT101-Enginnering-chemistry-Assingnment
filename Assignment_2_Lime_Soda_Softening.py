# Assignment 2: Boiler Water Treatment and Softening

def lime_soda_calculation():
    print("\nEnter salt concentrations in mg/L.")
    volume = float(input("Water volume to be treated (L): "))
    ca_hco3 = float(input("Ca(HCO3)2 concentration (mg/L): "))
    mg_hco3 = float(input("Mg(HCO3)2 concentration (mg/L): "))
    ca_so4 = float(input("CaSO4 concentration (mg/L): "))
    mg_so4 = float(input("MgSO4 concentration (mg/L): "))

    concentrations = [ca_hco3, mg_hco3, ca_so4, mg_so4]
    if volume <= 0 or any(value < 0 for value in concentrations):
        print("Enter a positive water volume and non-negative concentrations.")
        return

    # Theoretical stoichiometric requirements for pure chemicals.
    lime_mg_per_litre = (
        (74 / 162) * ca_hco3
        + (148 / 146) * mg_hco3
        + (74 / 120) * mg_so4
    )
    soda_mg_per_litre = (
        (106 / 136) * ca_so4
        + (106 / 120) * mg_so4
    )

    lime_total_g = lime_mg_per_litre * volume / 1000
    soda_total_g = soda_mg_per_litre * volume / 1000

    print(f"Theoretical lime [Ca(OH)2] = {lime_total_g:.2f} g")
    print(f"Theoretical soda ash [Na2CO3] = {soda_total_g:.2f} g")
    print("Assumption: complete reaction and 100% pure chemicals.")


def compare_methods():
    methods = {
        "1": (
            "Lime-Soda process",
            "Lime and soda react with dissolved calcium and magnesium salts to form precipitates.",
            "Suitable for large-scale treatment and can remove temporary and permanent hardness."
        ),
        "2": (
            "Zeolite process",
            "Sodium zeolite exchanges its sodium ions for calcium and magnesium ions in hard water.",
            "Simple operation; zeolite can be regenerated using brine."
        ),
        "3": (
            "Ion Exchange process",
            "Cation and anion exchange resins remove dissolved ions from water.",
            "Can produce very high-purity or demineralized water."
        )
    }

    print("\nWATER-SOFTENING METHODS")
    for number, details in methods.items():
        name, principle, advantage = details
        print(f"\n{number}. {name}")
        print("Working principle:", principle)
        print("Major advantage:", advantage)


def main():
    while True:
        print("\n1. Calculate lime and soda requirement")
        print("2. Compare softening methods")
        print("0. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            lime_soda_calculation()
        elif choice == "2":
            compare_methods()
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
