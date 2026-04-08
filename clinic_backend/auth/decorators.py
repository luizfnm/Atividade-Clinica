from functools import wraps
from flask import request, jsonify
from config.database import SessionLocal
from models.ADM import ADM

# Função inteligente que vasculha as tabelas do seu projeto atrás do token
def obter_usuario_por_token(token):
    with SessionLocal() as session:
        # 1. Tenta encontrar na tabela de Administradores
        adm = session.query(ADM).filter(ADM.token == token).first()
        if adm:
            adm.role = 'admin' # Injeta a permissão do quadro
            return adm

        # Futuramente, você pode adicionar aqui a busca por Vet e Tutor!
        # ex: vet = session.query(Vet).filter(Vet.token == token).first()
        
        return None

def roles_required(*roles):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            token = request.headers.get('Authorization')
            if not token:
                return jsonify({"erro": "Token ausente"}), 401
            
            
            token_clean = token.split(" ")[1] if " " in token else token

            
            user = obter_usuario_por_token(token_clean)

            if not user:
                return jsonify({"erro": "Token inválido ou não encontrado no banco de dados"}), 401

            
            if getattr(user, 'role', None) not in roles:
                return jsonify({"erro": f"Acesso negado para o cargo: {getattr(user, 'role', 'desconhecido')}"}), 403
            
            return f(*args, user=user, **kwargs)
        return decorated_function
    return decorator