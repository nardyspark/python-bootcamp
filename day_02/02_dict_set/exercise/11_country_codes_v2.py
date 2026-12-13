# TODO: Add more country codes
country_codes = {
    "PH": "Philippines",
    "US": "United States",
    "NZ": "New Zealand",
    "IR": "IRAN",
}

# TODO: Print the country for the given country code
country_code = input("Enter country code: ").upper()
print(country_codes.get(country_code))
