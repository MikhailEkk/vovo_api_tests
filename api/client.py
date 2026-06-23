import requests
from config.settings import BASE_URL


class ApiClient:

    def get(self, endpoint, **kwargs):

        return requests.get(
            BASE_URL + endpoint,
            **kwargs
        )


    def post(self, endpoint, body, **kwargs):

        return requests.post(
            BASE_URL + endpoint,
            json=body,
            **kwargs
        )