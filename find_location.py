

import requests
from geopy.distance import geodesic

class FindLocation:
    def __init__(self):
        self.cities = [
            {"name": "Երևան", "coords": (40.1792, 44.4991)},
            {"name": "Գյումրի", "coords": (40.7894, 43.8476)},
            {"name": "Վանաձոր", "coords": (40.8128, 44.4883)},
            {"name": "Նոր գյուղ", "coords": (40.2074, 44.6056)},
            {"name": "Արարատ", "coords": (39.8300, 44.7031)},
            {"name": "Աշտարակ", "coords": (40.2991, 44.3620)},
            {"name": "Կապան", "coords": (39.2076, 46.4058)},
            {"name": "Իջևան", "coords": (40.8764, 45.1475)},
            {"name": "Սևան", "coords": (40.5481, 44.9491)},
            {"name": "Մարտունի", "coords": (40.1469, 45.3041)},
            {"name": "Գորիս", "coords": (39.5111, 46.3438)},
            {"name": "Եղեգնաձոր", "coords": (39.7636, 45.3333)},
        ]

    def get_client_location(self):
        response = requests.get("https://ipinfo.io/json")
        data = response.json()
        loc = data["loc"]
        return tuple(map(float, loc.split(',')))

    def find_closest_city(self, client_coords):
        closest_city = None
        min_distance = float("inf")

        for city in self.cities:
            city_coords = city["coords"]
            distance = geodesic(client_coords, city_coords).kilometers
            if distance < min_distance:
                min_distance = distance
                closest_city = city["name"]

        return closest_city





