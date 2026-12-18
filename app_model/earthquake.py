class EarthquakeRecord:
    """Represents an individual earthquake record."""

    def __init__(self, place, mag, depth_km):
        self.place = place
        self.mag = float(mag)
        self.depth_km = float(depth_km)

    def is_strong(self):
        """Check whether the magnitude is 5.0 or above."""
        return self.mag >= 5.0

    def summary(self):
        """Return a summary of the earthquake."""
        return (
            f"Location: {self.place}, "
            f"Magnitude: {self.mag}, "
            f"Depth: {self.depth_km} km"
        )


# Test the class
if __name__ == "__main__":

    earthquake1 = EarthquakeRecord("London", 3.5, 10)
    earthquake2 = EarthquakeRecord("Tokyo", 5.0, 20)
    earthquake3 = EarthquakeRecord("Istanbul", 6.8, 15)

    assert earthquake1.is_strong() is False
    assert earthquake2.is_strong() is True
    assert earthquake3.is_strong() is True

    print(earthquake1.summary())
    print(earthquake2.summary())
    print(earthquake3.summary())

    print("All OOP tests passed successfully.")