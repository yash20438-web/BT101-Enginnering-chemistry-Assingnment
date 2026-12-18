# Assignment 4: Polymer Classification and Identification

POLYMERS = {
    "PVC": {
        "type": "Thermoplastic",
        "monomers": "Vinyl chloride",
        "properties": "Chemical resistant, durable, good electrical insulation",
        "uses": "Pipes, cable insulation, flooring"
    },
    "PMMA": {
        "type": "Thermoplastic",
        "monomers": "Methyl methacrylate",
        "properties": "Transparent, lightweight, weather resistant",
        "uses": "Acrylic sheets, lenses, signboards"
    },
    "TEFLON": {
        "type": "Thermoplastic fluoropolymer",
        "monomers": "Tetrafluoroethylene",
        "properties": "Chemically inert, low friction, heat resistant",
        "uses": "Non-stick coatings, seals, chemical linings"
    },
    "NYLON-6": {
        "type": "Thermoplastic polyamide",
        "monomers": "Caprolactam",
        "properties": "Strong, wear resistant, good abrasion resistance",
        "uses": "Textiles, gears, bearings"
    },
    "NYLON-6,6": {
        "type": "Thermoplastic polyamide",
        "monomers": "Hexamethylenediamine and adipic acid",
        "properties": "High strength, toughness, abrasion resistance",
        "uses": "Fibres, machine parts, tyre cord"
    },
    "POLYESTER": {
        "type": "Thermoplastic (common PET type)",
        "monomers": "Ethylene glycol and terephthalic acid",
        "properties": "Strong, dimensionally stable, good chemical resistance",
        "uses": "Textile fibres, bottles, packaging"
    },
    "PHENOL-FORMALDEHYDE": {
        "type": "Thermosetting",
        "monomers": "Phenol and formaldehyde",
        "properties": "Hard, heat resistant, good electrical insulation",
        "uses": "Electrical switches, laminates, moulded parts"
    },
    "UREA-FORMALDEHYDE": {
        "type": "Thermosetting",
        "monomers": "Urea and formaldehyde",
        "properties": "Hard, rigid, good surface finish, electrical insulation",
        "uses": "Adhesives, plywood, electrical fittings"
    },
    "BUNA-N": {
        "type": "Elastomer; vulcanized rubber forms a cross-linked network",
        "monomers": "1,3-butadiene and acrylonitrile",
        "properties": "Oil and fuel resistant, flexible",
        "uses": "Oil seals, fuel hoses, gaskets"
    },
    "BUNA-S": {
        "type": "Elastomer; vulcanized rubber forms a cross-linked network",
        "monomers": "1,3-butadiene and styrene",
        "properties": "Good abrasion resistance, resilient",
        "uses": "Tyres, footwear soles, conveyor belts"
    }
}

BIODEGRADABLE_POLYMERS = {
    "PLA": "Polylactic acid; used in compostable packaging and some medical products.",
    "PHB": "Polyhydroxybutyrate; a microbial polyester used in biodegradable packaging.",
    "PCL": "Polycaprolactone; used in selected biomedical and biodegradable applications."
}


def main():
    while True:
        print("\nPOLYMER IDENTIFICATION SYSTEM")
        print("Available polymers:", ", ".join(POLYMERS.keys()))
        print("Enter BIO for biodegradable polymers or EXIT to quit.")
        choice = input("Enter polymer name: ").strip().upper()

        if choice == "EXIT":
            break
        elif choice == "BIO":
            print("\nBIODEGRADABLE POLYMERS")
            for name, description in BIODEGRADABLE_POLYMERS.items():
                print(name + ":", description)
        elif choice in POLYMERS:
            info = POLYMERS[choice]
            print("\nName:", choice)
            print("Classification:", info["type"])
            print("Monomer(s):", info["monomers"])
            print("Properties:", info["properties"])
            print("Engineering applications:", info["uses"])
        else:
            print("Polymer not found. Check the spelling and try again.")


if __name__ == "__main__":
    main()
