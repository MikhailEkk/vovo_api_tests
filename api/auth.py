from api.client import ApiClient


class ApiAuth:
        
    def __init__(self):
       self.client = ApiClient()
       self.token = None
    
    def login(self, username, password):
        response = self.client.post(
            "/auth/login",
            json = {
                "username": username,
                "password": password,
            }
        )
        
        self.token = response.json()["accessToken"]
        
        return response
    
    def get_curr_user(self, token):
        return self.client.get(
            "/auth/me",
            headers = {
                "Authorization": f"Bearer {token}",
            }
        )
        
    