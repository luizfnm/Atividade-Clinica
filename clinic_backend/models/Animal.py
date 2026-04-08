from sqlalchemy import Column, Integer, String, Date, ForeignKey
from config.database import Base

class Animal(Base):
   __tablename__ = "animais"

   id = Column(Integer, primary_key=True)
   nome = Column(String, nullable=False)
   especie = Column(String)
   raca = Column(String)
   id_tutor = Column(Integer, ForeignKey('Tutor.id_cliente'))