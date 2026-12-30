import requests


class FakeStoreClient:
    def __init__(self, base_url: str = "https://fakestoreapi.com"):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.trust_env = False

    def get_all_users(self) -> requests.Response:
        return self.session.get(f"{self.base_url}/users")

    def get_user(self, user_id: int) -> requests.Response:
        return self.session.get(f"{self.base_url}/users/{user_id}")

    def create_user(self, payload: dict) -> requests.Response:
        return self.session.post(f"{self.base_url}/users", json=payload)

    def update_user(self, user_id: int, payload: dict) -> requests.Response:
        return self.session.put(f"{self.base_url}/users/{user_id}", json=payload)

    def delete_user(self, user_id: int) -> requests.Response:
        return self.session.delete(f"{self.base_url}/users/{user_id}")

    def get_nonexistent_page(self) -> requests.Response:
        return self.session.get(f"{self.base_url}/4221")
