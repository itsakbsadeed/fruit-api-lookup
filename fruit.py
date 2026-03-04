import requests
import json

BASE_URL = "https://www.fruityvice.com/api/fruit/"


def fetch_fruit(name):  # Fetch fruit data from FruityVice API using fruit name

    url = f"{BASE_URL}{name}"

    try:
        response = requests.get(url)

        if response.status_code == 200:
            return response.json()

        elif response.status_code == 404:
            print(f"Fruit '{name}' not found. {response.status_code}")
            return None

        else:
            print(f"Error: {response.status_code}")
            return None

    except requests.exceptions.RequestException:
        print("Could not connect to the API.")
        return None


def extract_fruit_info(data):  # Extract only required fields from API response

    fruit_info = {
        "name": data["name"],
        "id": data["id"],
        "family": data["family"],
        "sugar": data["nutritions"]["sugar"],
        "carbohydrates": data["nutritions"]["carbohydrates"]
    }
    return fruit_info


def print_human_readable(info):  # Print  human-readable format
    print(f"Name: {info['name']}")
    print(f"ID: {info['id']}")
    print(f"Family: {info['family']}")
    print(f"Sugar: {info['sugar']} g")
    print(f"Carbohydrates: {info['carbohydrates']} g")


def print_machine_readable(info):  # Print as JSON machine-readable output
    print(json.dumps(info))
