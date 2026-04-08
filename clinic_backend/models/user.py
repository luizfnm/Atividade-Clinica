from clinic_backend.models.base import dbfrom sqlalchemy import Column, Integer, String
from config.database import Base

class User(Base):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    senha = db.Column(db.String(255), nullable=False)

    role = Column(String(20), nullable=False, default='tutor')

    def to_dict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "email": self.email,
            "role": self.role
        }