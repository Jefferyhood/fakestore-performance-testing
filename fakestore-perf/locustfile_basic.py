from locust import HttpUser, task, between

class FakeStoreUser(HttpUser):
    host = "https://fakestoreapi.com"
    wait_time = between(1, 3)

    @task(3)
    def get_products(self):
        self.client.get("/products")

    @task(1)
    def get_carts(self):
        self.client.get("/carts")

    @task(1)
    def get_users(self):
        self.client.get("/users")
