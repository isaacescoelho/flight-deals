import requests

class DataManager:

    def __init__(self):
        self.url = "https://api.sheety.co/58ee6377d2a0a7190fb9b1e4ab0fd54e/flightDeals/prices"

    def update_iata(self, IATA, line):
        update_url = f"{self.url}/{line}"

        json = {
            "price": {
                "iataCode": IATA,
            }
        }

        requests.put(url=update_url, json=json)

    def get_sheet_info(self):
        get_url = f"{self.url}"

        response = requests.get(url=get_url).json()['prices']

        return response
