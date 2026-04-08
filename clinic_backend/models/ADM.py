from sqlalchemy import Column, Integer, String
from config.database import Base

class ADM(Base):
   __tablename__ = "ADM"

   id = Column(Integer, primary_key=True)
   email = Column(String, unique=True, nullable=False)
   password_hash = Column(String, nullable=False)
   token = Column(String)