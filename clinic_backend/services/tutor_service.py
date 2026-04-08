from config.database import SessionLocal
from models.tutor import Tutor

class TutorService:
   @staticmethod
   def create_tutor(data): # Mudei para 'create_tutor' para bater com a sua rota
       session = SessionLocal()
       novo_tutor = Tutor(
           nome=data["nome"],
           telefone=data.get("telefone"),
           email=data.get("email")
       )
       session.add(novo_tutor)
       session.commit()
       session.refresh(novo_tutor)
       session.close()
       return novo_tutor
   
   @staticmethod
   def list_tutores():
       session = SessionLocal()
       tutores = session.query(Tutor).all()
       session.close()
       return tutores

   @staticmethod
   def get_tutor(tutor_id):
       session = SessionLocal()
       tutor = session.query(Tutor).filter(Tutor.id_cliente == tutor_id).first()
       session.close()
       return tutor