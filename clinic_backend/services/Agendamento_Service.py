from config.database import SessionLocal
from models.Agendamento import Agendamento
from models.Animal import Animal
from models.vet import Vet

class AgendamentoService:
    @staticmethod
    def criar_agendamento(data):
        with SessionLocal() as session:
            animal = session.query(Animal).filter(Animal.id == data.get('animal_id')).first()
            vet = session.query(Vet).filter(Vet.id == data.get('vet_id')).first()

            if not animal or not vet:
                return None, "Animal ou Veterinário não encontrado"
            
            novo_agendamento = Agendamento(
                data_hora=data.get('data_hora'),
                animal_id=data.get('animal_id'),
                vet_id=data.get('vet_id'),
                tutor_id=animal.id_tutor,
                status="Pendente"
            )

            session.add(novo_agendamento)
            session.commit()
            session.refresh(novo_agendamento)
            return novo_agendamento, None

    @staticmethod
    def listar_por_usuario(user):
        session = SessionLocal() # Usando session manual para evitar que o objeto expire
        if user.role == 'tutor':
            consultas = session.query(Agendamento).filter(Agendamento.tutor_id == user.id).all()
        else:
            consultas = session.query(Agendamento).all()
        session.close()
        return consultas

    @staticmethod # ESTE MÉTODO AGORA ESTÁ DENTRO DA CLASSE
    def atualizar_status(agendamento_id, novo_status):
        session = SessionLocal()
        agendamento = session.query(Agendamento).filter(Agendamento.id == agendamento_id).first()
        
        if agendamento:
            agendamento.status = novo_status
            session.commit()
            session.refresh(agendamento)
            session.close()
            return agendamento
        
        session.close()
        return None