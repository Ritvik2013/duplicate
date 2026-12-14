country_code={"India": "0075",
              "Australia": "0025",
              "Nepal": "00775"}

print("The country code for India is")
print(country_code.get('India','NOT FOUND'))
print("The country code for Japan is")
print(country_code.get('Japan','NOT FOUND'))