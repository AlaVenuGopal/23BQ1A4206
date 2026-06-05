import requests

TOKEN = input("Paste Token: ")

headers = {
    "Authorization": f"Bearer {TOKEN}"
}

depots = requests.get(
    "http://4.224.186.213/evaluation-service/depots",
    headers=headers
)

vehicles = requests.get(
    "http://4.224.186.213/evaluation-service/vehicles",
    headers=headers
)

print("\nDEPOTS:")
print(depots.json())

print("\nVEHICLES:")
print(vehicles.json())