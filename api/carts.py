from api.client import ApiClient


class ApiCarts:

    def __init__(self):
        self.client = ApiClient()


    def get_cart(self, cart_id):

        return self.client.get(
            f"/carts/{cart_id}"
        )


    def add_cart(self, products, user_id):

        return self.client.post(
            "/carts/add",
            json = {
                "userId": user_id,
                "products": products
            }
        )
    
    #получение корзин пользователя
    def get_cart(self, user_id):

        return self.client.get(
            f"/carts/user/{user_id}"
        )
        
    
    def change_cart(self, cart_id, merge, new_products):

        return self.client.put(
            f"/carts/{cart_id}",
            json = {
                "merge": merge,
                "products": new_products
            }
            
        )
        
        
    def delete_cart(self, cart_id):
        return self.client.delete(
            f"/carts/{cart_id}"
        )