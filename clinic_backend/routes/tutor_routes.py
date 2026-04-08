from flask import Blueprint, request
from services.tutor_service import TutorService
from auth.decorators import roles_required

tutor_bp = Blueprint("tutor_bp", __name__)

@tutor_bp.route('/alguma-rota-de-criar-tutor', methods=['POST'])
@roles_required('admin') # <--- Isso garante a regra do quadro!
def criar_tutor(user): 
   data = request.json
   tutor = TutorService.create_tutor(data)
   return {"id": tutor.id_cliente, "nome": tutor.nome}, 201

@tutor_bp.route("/tutores", methods=["GET"])
def listar():
   tutores = TutorService.list_tutores()
   return[
       {"id": t.id, "nome": t.nome, "telefone": t.telefone, "email": t.email}
       for t in tutores
   ]

@tutor_bp.route("/tutores/<int:tutor_id>", methods=["GET"])
def obter(tutor_id):
   tutor = TutorService.get_tutor(tutor_id)
   if not tutor:
       return {"erro": "Tutor não encontrado"}, 404
   
   return {"id": tutor.id, "nome": tutor.nome, "telefone": tutor.telefone, "email": tutor.email}

@tutor_bp.route("/tutores/<int:tutor_id>", methods=["put"])
def atualizar(tutor_id):
   data = request.json
   tutor = TutorService.update_tutor(tutor_id, data)
   if not tutor:
       return {"erro": "Tutor não encontrado"}, 404
   return {"id": tutor.id, "nome": tutor.nome, "telefone": tutor.telefone, "email": tutor.email}

@tutor_bp.route("/tutores/<int:tutor_id>", methods=["DELETE"])
def deletar(tutor_id):
   ok = TutorService.delete_tutor(tutor_id)
   if not ok:
       return {"erro": "Tutor não encontrado"}, 404
   return {"mensagem": "Tutor removido com sucesso"}