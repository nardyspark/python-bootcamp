# TODO: Import km_to_miles and liters_per_100_km from converter
from converter import km_to_miles, liters_per_100_km
distance = 250
fuel = 20

kmtomile = km_to_miles(distance)
literperkm = liters_per_100_km(fuel, distance)
# TODO: Print "250 km is 155.4 miles"
# TODO: Print "Fuel use: 8.0 L per 100 km"


def main():
    result = km_to_miles(100)
    print(result)
    print(f"250 km is {kmtomile} miles")
    print(f"Fuel use {literperkm} L per 100 km")
if __name__=="__main__":
    main()
