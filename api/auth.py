from api.client import ApiClient


class ApiAuth:
        
    def __init__(self):
       self.client = ApiClient()
       self.token: str = ""
    
    def login(self, username: str, password: str):
        response = self.client.post(
            "/auth/login",
            body = {
                "username": username,
                "password": password,
            }
        )
        
        data = response.json()
        
        if "accessToken" in data:
            self.token = data["accessToken"]
        
        return response
    
    def get_curr_user(self, token: str):
        return self.client.get(
            "/auth/me",
            headers = {
                "Authorization": f"Bearer {token}",
            }
        )
        
        
    def get_curr_user_without_token(self):
        return self.client.get(
            "/auth/me"
        )
        
    