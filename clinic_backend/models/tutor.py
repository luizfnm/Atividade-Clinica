from sqlalchemy import Column, Integer, String
from config.database import Base

class Tutor(Base):
   __tablename__ = "Tutor" 

   id_cliente = Column(Integer, primary_key=True)
   nome = Column(String(200), nullable=False)
   telefone = Column(String(20))
   email = Column(String(200))
  