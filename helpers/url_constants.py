class URLConstants:
    api_url = 'https://stellarburgers.education-services.ru/'
    create_user = '/api/auth/register'
    user_login = '/api/auth/login'
    user_change = '/api/auth/user'
    orders_create = '/api/orders'
    order_user = '/api/orders'
    ingridients = '/api/ingridients'


    def make_url(self, path):
        return f"{self.api_url}{path}"
    
    def get_create_user_url(self):
        return self.make_url(self.create_user)

    def get_user_login_url(self):
        return self.make_url(self.user_login)

    def get_user_change_url(self):
        return self.make_url(self.user_change)

    def get_orders_create_url(self):
        return self.make_url(self.orders_create)
    
    def get_order_user_url(self):
        return self.make_url(f'{self.order_user}')
    
    def get_ingridients_url(self):
        return self.make_url(f'{self.ingridients}')
