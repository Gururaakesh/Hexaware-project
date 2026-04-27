from sqlalchemy.orm import Session
from app.repositories.user_repo import UserRepository
from app.domain.user import User
from app.infra.models import UserModel

class UserRepoImpl(UserRepository):

    def __init__(self, db: Session):
        self.db = db

    def create(self, user: User):
        obj = UserModel(name=user.name, email=user.email)
        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)
        return User(obj.id, obj.name, obj.email)

    def get_all(self):
        users = self.db.query(UserModel).all()
        return [User(u.id, u.name, u.email) for u in users]

    def get(self, user_id: int):
        u = self.db.query(UserModel).filter(UserModel.id == user_id).first()
        return User(u.id, u.name, u.email) if u else None

    def update(self, user_id: int, user: User):
        u = self.db.query(UserModel).filter(UserModel.id == user_id).first()
        if not u:
            return None
        u.name = user.name
        u.email = user.email
        self.db.commit()
        return User(u.id, u.name, u.email)

    def delete(self, user_id: int):
        u = self.db.query(UserModel).filter(UserModel.id == user_id).first()
        if not u:
            return False
        self.db.delete(u)
        self.db.commit()
        return True