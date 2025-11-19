from moc import ABC, abstractclassmethod

class User(ABC):
    @abstractclassmethod
    def _init_(self, id:int, nome:str, telefone:int, email:str, senha:str):
        self.id = id
        self.name = nome
        self.telefone = telefone
        self.email = email
        self.senha = senha

    @abstractclassmethod
    def editarPerfil():
        pass