from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from config.database import Base

class Agendamento(Base):
    __tablename__ = 'agendamentos'
    
    id = Column(Integer, primary_key=True)
    data_hora = Column(DateTime, nullable=False)
    status = Column(String(20), default="Pendente")
    
    
    animal_id = Column(Integer, ForeignKey('animais.id'), nullable=False)
    vet_id = Column(Integer, ForeignKey('Vet.id'), nullable=False)
    tutor_id = Column(Integer, ForeignKey('Tutor.id_cliente'), nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "data_hora": self.data_hora.strftime("%d/%m/%Y %H:%M") if self.data_hora else None,
            "status": self.status,
            "animal_id": self.animal_id,
            "vet_id": self.vet_id,
            "tutor_id": self.tutor_id
        }