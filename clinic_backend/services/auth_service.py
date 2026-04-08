from config.database import SessionLocal
from models.ADM import ADM
from werkzeug.security import generate_password_hash, check_password_hash
import secrets

class AuthService:

   @staticmethod
   def register(data):
       session = SessionLocal()
       adm = ADM(
           email=data["email"],
           password_hash=generate_password_hash(data["password"])
       )
       session.add(adm)
       session.commit()
       session.refresh(adm)
       session.close()
       return adm
   
   @staticmethod
   def login(data):
       session = SessionLocal()
       print(data)
       print(data["email"])
       adm = session.query(ADM).filter(ADM.email == data["email"]).first()
       print(1)
       if not adm:
           session.close()
           return None
       print(2)
       if not check_password_hash(adm.password_hash, data["password"]):
           print(3)
           session.close()
           return None

       adm.token = secrets.token_hex(32)
       session.commit()
       session.refresh(adm)
       session.close
       return adm

   @staticmethod
   def get_adm_by_token(token):
       session = SessionLocal()
       adm = session.query(ADM).filter(ADM.token == token).first()
       session.close()
       return adm
