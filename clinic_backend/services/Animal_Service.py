from config.database import SessionLocal
from models.Animal import Animal

class AnimalService:
    
   @staticmethod
   def get_by_id(animal_id):
       return Animal.query.get(animal_id)

   @staticmethod
   def delete_com_permissao(animal_id, user):
       with SessionLocal() as session:
           animal = session.query(Animal).filter(Animal.id == animal_id).first()
            
           if not animal:
               return False, "Animal não encontrado"

           
           if user.role == 'tutor' and animal.tutor_id != user.id:
               return False, "Permissão negada: Este animal não pertence a você"
            
           
           session.delete(animal)
           session.commit()
            
           return True, "Animal removido com sucesso"

   
   @staticmethod
   def create_Animal(data):
       session = SessionLocal()
       animal = Animal(**data)
       session.add(animal)
       session.commit()
       session.refresh(animal)
       session.close()
       return animal
   
   @staticmethod
   def list_animais():
      session = SessionLocal()
      animais = session.query(Animal).all()
      session.close()
      return animais

   @staticmethod
   def get_animal(animal_id):
       pass
  
   @staticmethod
   def update_animal(animal_id, data):
       pass

   @staticmethod
   def delete_animal(animal_id):
       pass