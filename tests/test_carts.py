from api.carts import ApiCarts

class TestCarts:
    def test_get_carts_user(self):
        
        cart = ApiCarts()
        
        response = cart.get_user_carts(
            user_id = 5
        )
        
        assert response.status_code == 200, f"Ожидался код 200, получен {response.status_code}"
        
        data = response.json()
        
        assert data["carts"][0]["id"] == 5, "Идентификатор пользователя не совпадает с искомым"
        assert data["carts"][0]["products"][0]["id"] == 161, "Идентификатор корзины не совпадает с искомым"
        assert data["total"] == 1, "Общее количество корзин не совпадает"
        
    
    def test_get_cart_by_id(self):
        
        cart = ApiCarts()
        
        response = cart.get_cart(
            cart_id = 1
        )
        
        assert response.status_code == 200, f"Ожидался код 200, получен {response.status_code}"
        
        data = response.json()
        
        assert data["id"] == 1, "Идентификатор корзины не совпадает с искомым"
        assert data["products"][0]["id"] == 162, "Идентификатор корзины не совпадает с искомым"
        assert data["total"] == 13037.88, "Стоимость корзины до вычета скидок не совпадает"
    
    
    def test_add_cart(self):
        
        cart = ApiCarts()
        
        response = cart.add_cart(
            user_id = 1,
            products = [
                {
                    "id": 144,
                    "quantity": 4,
                },
                {
                    "id": 98,
                    "quantity": 1,
                },
            ]
        )
        
        assert response.status_code == 201, f"Ожидался код 201, получен {response.status_code}"
        
        data = response.json()
        
        assert data["userId"] == 1, "Идентификатор пользователя не совпадает с искомым"
        assert data["products"][1]["id"] == 144, "Идентификатор товара не совпадает с искомым"
        assert data["products"][0]["title"] == "Rolex Submariner Watch", "Название товара не совпадает с ожидаемым"
        
        
    def test_update_cart(self):
        
        cart = ApiCarts()
        
        response = cart.get_cart(
            cart_id = 1
        )
        
        assert response.status_code == 200, f"Ожидался код 200, получен {response.status_code}"
        
        data = response.json()
        
        totalProducts = data["totalProducts"] # получаем количество товаров в корзине до обновления
        
        response = cart.change_cart(
            cart_id = 1,
            merge = True,
            new_products = [
                {
                    "id": 1,
                    "quantity": 1,
                },
            ]
        )
        
        assert response.status_code == 200, f"Ожидался код 200, получен {response.status_code}"
        
        data = response.json()
        
        totalProductsAfterUpdate = totalProducts + 1
        
        assert data["userId"] == 1, "Идентификатор пользователя не совпадает с искомым"
        assert data["totalProducts"] == totalProductsAfterUpdate, "Количество товаров в корзине подсчиталось не корректно"
        
        
    def test_delete_cart(self):
        
        cart = ApiCarts()
        
        response = cart.delete_cart(
            cart_id = 1
        )
        
        assert response.status_code == 200, f"Ожидался код 200, получен {response.status_code}"
        
        data = response.json()
        
        assert data["id"] == 1, "Идентификатор корзины не совпадает с искомым"
        assert data["isDeleted"] == True, "Статус удаления корзины не изменился"
        assert response.headers["Content-Type"] == "application/json; charset=utf-8", "Неверный тип контента"
        
        
    def test_get_cart_with_non_existent_userId(self):
        
        cart = ApiCarts()
        
        response = cart.get_user_carts(
            user_id = -2
        )
        
        assert response.status_code == 404, f"Ожидался код 404, получен {response.status_code}"
        
        data = response.json()
        
        assert data["message"] == "User with id '-2' not found", "Текст ошибки не соотвествует ожидаемому"