import requests

class FlightManager:
    def __init__(self):
        self.sheet_endpoint = "https://test.api.amadeus.com"
        key="ToyxWv5eb1ELLpYAWDuTquITEsVbl15M"
        secret="5qfmPIrIBk3ArKZF"
        #self.access_token = "xfGfKkl7ozKJihiUGPwXNpY3cW8p"

        access_header = {
            "Content-Type": "application/x-www-form-urlencoded",
        }

        access_params = {
            "grant_type": "client_credentials",
            "client_id": key,
            "client_secret": secret,
        }

        self.access_token = requests.post(url="https://test.api.amadeus.com/v1/security/oauth2/token", data=access_params, headers=access_header).json()['access_token']

        self.headers = {
            "Authorization": f"Bearer {self.access_token}",
        }

    def get_IATA_code(self, city: str):
        params = {
            "keyword": city,
        }

        response = requests.get(url=f"{self.sheet_endpoint}/v1/reference-data/locations/cities",
                                params=params,
                                headers=self.headers).json()

        return response['data'][0]["iataCode"]


    def search_flight_offers_post(self, origin, destination, departure_date, adults):
        url = f"{self.sheet_endpoint}/v2/shopping/flight-offers"

        body = {
            "currencyCode": "USD",
            "originDestinations": [
                {
                    "id": "1",
                    "originLocationCode": origin,
                    "destinationLocationCode": destination,
                    "departureDateTimeRange": {
                        "date": departure_date,
                        "dateWindow": f"P3D"
                    }
                }
            ],
            "travelers": [
                {"id": str(i + 1), "travelerType": "ADULT"} for i in range(adults)
            ],
            "sources": ["GDS"]
        }

        response = requests.post(url=url, headers=self.headers, json=body)

        response = response.json()['data'][0]

        return {
            "price": response['price']['total'],
            "start": response['itineraries'][0]['segments'][0]['departure']['iataCode'],
            "end": response['itineraries'][0]['segments'][-1]['arrival']['iataCode'],
            "time_start": response['itineraries'][0]['segments'][0]['departure']['at'],
            "time_end": response['itineraries'][0]['segments'][-1]['arrival']['at'],
            "number_of_people": adults,
        }