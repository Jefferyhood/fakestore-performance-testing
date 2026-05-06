from locust import HttpUser, task, constant

class FakeStoreUser(HttpUser):
    host = "https://fakestoreapi.com"
    wait_time = constant(0)  # no wait time - max pressure

    @task(5)
    def hit_all_products(self):
        # hit a large number of products in sequence
        for pid in range(1, 21):   # 20 requests each task
            self.client.get(f"/products/{pid}", name="GET /products/:id")

    @task(3)
    def hit_products_root(self):
        # root request is cheaper - spam it
        for _ in range(5):
            self.client.get("/products", name="GET /products")

    @task(2)
    def hit_carts(self):
        for _ in range(5):
            self.client.get("/carts", name="GET /carts")

    @task(2)
    def hit_users(self):
        for _ in range(5):
            self.client.get("/users", name="GET /users")
