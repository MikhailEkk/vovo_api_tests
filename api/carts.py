from api.client import ApiClient


class ApiCarts:

    def __init__(self):
        self.client = ApiClient()


    def get_cart(self, cart_id: int):

        return self.client.get(
            f"/carts/{cart_id}"
        )


    def add_cart(self, products: list, user_id: int):

        return self.client.post(
            "/carts/add",
            body = {
                "userId": user_id,
                "products": products
            }
        )
    
    
    #получение корзин пользователя
    def get_user_carts(self, user_id: int):

        return self.client.get(
            f"/carts/user/{user_id}"
        )
        
    
    def update_cart(self, cart_id: int, merge: bool, new_products: list):

        return self.client.put(
            f"/carts/{cart_id}",
            body = {
                "merge": merge,
                "products": new_products
            }
            
        )
        
        
    def delete_cart(self, cart_id: int):
        return self.client.delete(
            f"/carts/{cart_id}"
        )