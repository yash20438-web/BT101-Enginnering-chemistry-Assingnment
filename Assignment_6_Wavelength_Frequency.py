# Assignment 6: Wavelength to Frequency Conversion

def main():
    speed_of_light = 3.0e8  # metres per second

    wavelength_um = float(input("Enter wavelength in micrometres (um): "))

    if wavelength_um <= 0:
        print("Wavelength must be greater than zero.")
        return

    wavelength_m = wavelength_um * 1e-6
    frequency_hz = speed_of_light / wavelength_m
    wavenumber_cm = 10000 / wavelength_um

    print(f"Frequency = {frequency_hz:.4e} Hz")
    print(f"Wavenumber = {wavenumber_cm:.2f} cm^-1")


if __name__ == "__main__":
    main()
