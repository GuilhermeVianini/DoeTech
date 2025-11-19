from models.Persistency import Persistency
from models.Ong import Ong
from models.Doador import Doador

class UserFactory:
    @staticmethod
    def criarUsuario(id:int, nome:str, email:str, senha:str, telefone:int, tipo_usuario:str):
        if id in Persistency.get_instance().get_usuarios():
            print("ID de usuário já existe.")
            return False
        elif tipo_usuario == 'Ong':
            return Ong(id, nome, telefone, email, senha)
        elif tipo_usuario == 'Doador':
            return Doador(id, nome, telefone, email, senha)
        else:
            return None