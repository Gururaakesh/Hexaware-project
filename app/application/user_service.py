from app.repositories.user_repo import UserRepository
from app.domain.user import User

class UserService:
    def __init__(self, repo: UserRepository):
        self.repo = repo

    def create(self, name: str, email: str):
        return self.repo.create(User(None, name, email))

    def get_all(self):
        return self.repo.get_all()

    def get(self, user_id: int):
        return self.repo.get(user_id)

    def update(self, user_id: int, name: str, email: str):
        return self.repo.update(user_id, User(user_id, name, email))

    def delete(self, user_id: int):
        return self.repo.delete(user_id)