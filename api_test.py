import requests

url = "https://pokeapi.co/api/v2/location-area/"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()  # Raise an error for bad status codes (4xx, 5xx)

    data = response.json()
    print("Status Code:", response.status_code)
    print("Response JSON:")
    print(data)

except requests.exceptions.RequestException as e:
    print("An error occurred:", e)