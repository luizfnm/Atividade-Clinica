from flask import Blueprint, request
from services.auth_service import AuthService

auth_bp = Blueprint("auth_bp", __name__)

@auth_bp.route("/register", methods=["POST"])
def register():
   data = request.json
   adm = AuthService.register(data)
   return {"id": adm.id, "email": adm.email}, 201

@auth_bp.route("/login", methods=["POST"])
def login():
   data = request.json
   adm = AuthService.login(data)
  
   if not adm:
       return{"erro": "Credenciais invalidas"}, 401

   return {"token": adm.token}