from modeçs.User import User
from models.persistency import Persistency
from models.doador import Doador

class Ong(User):
    def __init__(self, id:int, nome:str, telefone:int, email:str, senha:str):
        self.id = id
        self.name = nome
        self.telefone = telefone
        self.email = email
        self.senha = senha
        self.recebidos = []

    def receber(self, produto, qnt_Doar:int):
            if produto.quantity ==0:
                print("Produto indisponível para doação.")
                return False
            elif produto.quantity < qnt_Doar:
                print("Quantidade solicitada maior que a disponível.")
                return False
            print(f"O produto é {produto.name} e a quantidade doada é {qnt_Doar}.")
            confirmação = input("Deseja aceitar a doação? (s/n): ").upper()
            if confirmação == 'S':
                return True
            else:
                print("Erro na aceitação da doação.")
                return False
            
    def realizarComentario(self, produto):
            recebido = 0
            for i in self.recebidos:
                if i == produto.product_id:
                    recebido = 1
                if produto.comments.get(self.id) == None:
                    comentario=input("Faça um comentário sobre o produto recebido: ")
                    produto.coments[self.id]-comentario
                    return True
            if recebido == 0:
                print("Você não recebeu esse produto, não pode comentar.")
                return False

#implementar
def editarPerfil():
    pass