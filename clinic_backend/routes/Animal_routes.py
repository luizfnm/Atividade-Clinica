from flask import Blueprint, request, jsonify
from services.Animal_Service import AnimalService
from auth.decorators import roles_required


animal_bp = Blueprint('animal_bp', __name__)


@animal_bp.route('/animal/<int:id>', methods=['DELETE'])
@roles_required('admin', 'vet', 'tutor')
def excluir_animal(id, user):
    sucesso, mensagem = AnimalService.delete_com_permissao(id, user)
    
    if not sucesso:
        return jsonify({"erro": mensagem}), 403
        
    return jsonify({"mensagem": mensagem}), 200


@animal_bp.route("/animais", methods=["POST"])
@roles_required('admin', 'vet', 'tutor')
def criar(user):
   data = request.json
   Animal = AnimalService.create_Animal(data)
   return {"id": Animal.id, "nome": Animal.nome}, 201
     

@animal_bp.route("/animais", methods=["GET"])
@roles_required('admin', 'vet', 'tutor')
def listar(user):
   animais = AnimalService.list_animais()
   return [
       {"id": a.id, "nome": a.nome, "especie": a.especie, "raca": a.raca}
       for a in animais
    ]


@animal_bp.route("/animais/<int:animal_id>", methods=["GET"])
def obter(animal_id):
    Animal = AnimalService.get_animal(animal_id)
    if not Animal:
       return {"erro": "Animal não encontrado"}, 404
    return {
        "id": Animal.id, 
        "nome": Animal.nome, 
        "especie": Animal.especie, 
        "raca": Animal.raca, 
        "sexo": Animal.sexo, 
        "data_nascimento": Animal.nascimento, 
        "id_tutor": Animal.tutor_id
    }

@animal_bp.route("/animais/<int:animal_id>", methods=["PUT"])
def atualizar(animal_id):
   data = request.json
   Animal = AnimalService.uptade_Animal(animal_id, data)
   if not Animal:
       return {"erro": "Animal não encontrado"}, 404
   return {
       "id": Animal.id, 
       "nome": Animal.nome, 
       "especie": Animal.especie, 
       "raca": Animal.raca, 
       "sexo": Animal.sexo, 
       "data_nascimento": Animal.nascimento, 
       "id_tutor": Animal.tutor_id
    }