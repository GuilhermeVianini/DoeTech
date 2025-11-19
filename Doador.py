from models.User import User
from models.Produt import Product
from models.Persistency import Persistency

class Doador(User):
    def __init__(self, id:int, nome:str, telefone:int, email:str, senha:str):
        self.id = id
        self.name = nome
        self.telefone = telefone
        self.email = email
        self.senha = senha
        self.doados = []
    
    def criarEPublicarProduto(product_name, description, fabrication_date, genre, location, new_product, quantity, doador_id):
        novoProduto = Product(product_name, description, fabrication_date, genre, location, new_product, len(Persistency.get_instance().get_produtos-disponiveis())+1, quantity, doador_id)
        Persistency.get_instance().set_novo_produto(novoProduto.product_id, novoProduto)
        print("Produto criado e publicado com sucesso.")
        Persistency.get_instance().get_usuarios()[doador_id][1].meusProdutos.append(novoProduto.product_id)
        return True
    
    def doar(self, produto, organizacao):
        print(f"O produto é {produto.name} e a quantidade doada é {qnt_Doar}.")
        doacao = input("Deseja realizar a doação? (s/n): ").upper()
        if doacao == 'S':
            return True
        else:
            print("Doação cancelada.")
            return False
        
#implementar
def editarPerfil():
    pass