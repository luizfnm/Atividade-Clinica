from flask import Blueprint, request, jsonify
from services.Agendamento_Service import AgendamentoService
from auth.decorators import roles_required


agendamento_bp = Blueprint('agendamento_bp', __name__)


@agendamento_bp.route('/agendar', methods=['POST'])
@roles_required('admin', 'tutor') # Conforme o quadro, ADM e Tutor podem agendar
def agendar(user):
    data = request.get_json()
    
    
    agendamento, erro = AgendamentoService.criar_agendamento(data)
    
    if erro:
        return jsonify({"erro": erro}), 400
        
    return jsonify(agendamento.to_dict()), 201

@agendamento_bp.route('/listar', methods=['GET'])
@roles_required('admin', 'vet', 'tutor') # Todos podem ver, mas com restrições de filtro
def listar(user):
    # O serviço já filtra: Tutor vê os dele, ADM/Vet veem tudo
    consultas = AgendamentoService.listar_por_usuario(user)
    
    return jsonify([c.to_dict() for c in consultas]), 200

@agendamento_bp.route('/<int:id>/status', methods=['PATCH'])
@roles_required('admin', 'vet') 
def mudar_status(user, id):
    data = request.get_json()
    novo_status = data.get('status')
    
    if novo_status not in ['Concluído', 'Cancelado', 'Pendente']:
        return jsonify({"erro": "Status inválido"}), 400
        
    agendamento = AgendamentoService.atualizar_status(id, novo_status)
    
    if not agendamento:
        return jsonify({"erro": "Agendamento não encontrado"}), 404
        
    return jsonify(agendamento.to_dict()), 200