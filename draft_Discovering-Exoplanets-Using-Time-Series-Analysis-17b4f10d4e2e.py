# Description: Short example for Discovering Exoplanets Using Time Series Analysis.


import logging

import matplotlib.pyplot as plt
from data_io import read_csv
from scipy.signal import find_peaks


def main():
    logger = logging.getLogger(__name__)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )


    # Load the dataset
    data = read_csv("kepler_light_curve.csv")

    # Plot the light curve
    plt.figure(figsize=(12, 6))
    plt.plot(data["time"], data["brightness"], color="blue")
    plt.title("Light Curve of a Distant Star")
    plt.xlabel("Time (days)")
    plt.ylabel("Normalized Brightness")
    plt.savefig("light_curve_plot.png")
    plt.show()

    # Detect dips (negative peaks) in the light curve
    brightness = data["brightness"]
    inverted_brightness = 1 - brightness  # Invert brightness to detect dips as peaks
    peaks, _ = find_peaks(inverted_brightness, prominence=0.01)

    # Plot the detected transits
    plt.figure(figsize=(12, 6))
    plt.plot(data["time"], brightness, label="Light Curve")
    plt.scatter(
        data["time"][peaks], brightness[peaks], color="red", label="Detected Transits"
    )
    plt.title("Detected Exoplanet Transits")
    plt.xlabel("Time (days)")
    plt.ylabel("Normalized Brightness")
    plt.legend()
    plt.savefig("detected_transits_plot.png")
    plt.show()

    # Calculate time differences between peaks
    transit_times = data["time"][peaks]
    orbital_period = transit_times.diff().mean()

    logger.info(f"Estimated Orbital Period: {orbital_period:.2f} days")


if __name__ == "__main__":
    main()
