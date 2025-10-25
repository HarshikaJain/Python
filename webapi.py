import json
dict = {"Name":"Govinthan","Course":"python","Certification":"IBM"}
print(dict)
json_obj = json.dumps(dict) #dumps->convert dict to json
print(json_obj)
dict2 = json.loads(json_obj) #loads->convert json to dict
print(dict2)

import requests
url = "https://zenquotes.io/api/quotes"
response = requests.get(url)
quotes = response.json()
# Print the first 5 quotes
for i in range(5):
    print(f"{i+1}. {quotes[i]['q']} — {quotes[i]['a']}\n")

import requests

# Random product API
url = "https://api.freeapi.app/api/v1/public/randomproducts"
response = requests.get(url)
data = response.json()
print("Single product:")
print(data["data"]["data"][0]["title"]) 

# City name API
url = "https://api.citybik.es/v2/networks"
response = requests.get(url)
data = response.json()
print("\nSingle city bike network:")
print(data["networks"][0]["name"], "-", data["networks"][0]["location"]["city"])

url = "https://api.nationalize.io"
name = input("Enter your name: ")
response = requests.get(url, params={"name":name})
name_country = response.json()
print(name_country["country"][0]["country_id"])
