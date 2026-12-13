# TODO: Add more country codes
country_codes = {
    "PH": "Philippines",
    "US": "United States",
}

# TODO: Print the country for the given country code
# TODO: If the key is not found, print Unknown

country_code = input("Enter country code: ").upper()
print(country_codes.get(country_code))

for country in country_codes.keys():
    print(country)

# TODO: Print all codes
