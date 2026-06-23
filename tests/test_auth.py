from api.auth import ApiAuth

class TestAuthorization:
    def test_successful_login(self):

        auth = ApiAuth()

        response = auth.login(
            "emilys",
            "emilyspass"
        )

        assert response.status_code == 200, f"Ожидался код 200, получен {response.status_code}"

        data = response.json()

        assert auth.token != "", "Токен не получен" 
        assert data["username"] == "emilys", "Имя пользователя неверно" 
        
        
    def test_login_with_invalid_password(self):

        auth = ApiAuth()

        response = auth.login(
            "emilys",
            "emilyspass1"
        )

        assert response.status_code == 400, f"Ожидался код 400, получен {response.status_code}"

        data = response.json()

        assert auth.token == "", "Получен токен доступа!"
        assert data["message"] == "Invalid credentials"
    
    
    def test_get_current_user_with_token(self):

        auth = ApiAuth()

        response_login = auth.login(
            "emilys",
            "emilyspass"
        )

        assert response_login.status_code == 200, f"При авторизации пользователя ожидался код 200, получен {response_login.status_code}"

        token = auth.token
        
        response_get_user = auth.get_curr_user(token)
        
        assert response_get_user.status_code == 200, f"Ожидался код 200, получен {response_get_user.status_code}"
        
        data = response_get_user.json()
        
        assert data["id"] == 1, "Идентификатор пользователя не совпадает"
        assert data["username"] == "emilys", "Имя пользователя неверно " 
        
        
    def test_get_current_user_with_invalid_token(self):

        auth = ApiAuth()

        token = "Invalid token"
        
        response_get_user = auth.get_curr_user(token)
        
        assert response_get_user.status_code == 401, f"Ожидался код 401, получен {response_get_user.status_code}"
        
        data = response_get_user.json()
        
        assert data["message"] == "Invalid/Expired Token!", "Получено не корректное сообщение об ошибке"


    def test_get_current_user_without_token(self):

        auth = ApiAuth()
        
        response_get_user = auth.get_curr_user_without_token()
        
        assert response_get_user.status_code == 401, f"Ожидался код 401, получен {response_get_user.status_code}"
        
        data = response_get_user.json()
        
        assert data["message"] == "Access Token is required", "Получено не корректное сообщение об ошибке"
