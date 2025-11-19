from models.Ong import Ong
from models.Doador import Doador
from models.Product import Product
from models.Persistency import Persistency
from models.UserFactory import UserFactory

def cadastrarUsuario(id:int, nome, email, senha, telefone):
    novoUsuarioOng = UserFactory.criarUsuario(id, nome, email, senha, telefone, 'Ong')
    novoUsuarioDoador = UserFactory.criarUsuario(id, nome, email, senha, telefone, 'Doador')
    if novoUsuarioOng == False or novoUsuarioDoador == False:
        print("Tipo de usuário inválido.")
        return False
    Persistency.get_instance().set_novo_user(id, novoUsuarioOng, novoUsuarioDoador)
    print("Usuário cadastrado com sucesso.")
    return True

def computarDoacao(id_item:int, qnt:int):
    if Persistency.get_instance().get_produtos_doados().get(id_item) is None:
        Persistency.get_instance().get_produtos_doados()[id_item] = 0
    Persistency.get_instance().set_quantidade_disponiveis(id_item, qnt)
    return True

def realizarDoacao(produto:Product, ong:Ong, doador:Doador, qnt_Doar:int):
    pedido_aceito= pedido_aceito = computada=False
    pedido_realizado= ong.receber(produto, qnt_Doar)
    if pedido_realizado:
        pedido_aceito = doador.doar(produto, qnt_Doar)
    if pedido_aceito:
        ong.recebidos.append(produto.product_id)
        computada= computarDoacao(produto.product_id, qnt_Doar)
    if computada:
        print("Doação realizada com sucesso.")
        return True
    
def buscarProduto(pesquisa):
    lista_pesquisa=[]
    for i in Persistency.get_instance().get_produtos_disponiveis():
        if Persistency.get_instance().get_produtos_disponiveis()[i]. genre == pesquisa or Persistency.get_instance().get_produtos_disponiveis()[i].name == pesquisa:
            lista_pesquisa.append(Persistency.get_instance().get_produtos_disponiveis()[i])
    for i in lista_pesquisa:
        print(f'{i.name}, {i.description}, data de fabricação do produto: {i.fabrication_date}, localização do produto: {i.location}, quantidade disponível: {i.quantity},')
        if i.new_product:
            print("Produto novo")
        else:
            print("Produto usado")

def checarComentarios(id):
    dic_dos_produtos=Persistency.get_instance().get_produtos_disponiveis()
    if dic_dos_produtos.get(id) != None:
        for i in dic_dos_produtos[id].comments:
            print(dic_dos_produtos[id].comments[i])


### Exemplo
persistencia = Persistency.get_instance()
cadastrarUsuario(1, "Ong Exemplo", 'ong.email.com', 'senha123', '11999999999')
cadastrarUsuario(2, "Doador Exemplo", 'doador.email.com', 'senha456', '11888888888')
input()
computador=Doador.criarEPublicarProduto('Computador', 'intel i3', '2023-01-15', 'Pc', 'São Paulo', False, 1, 2)
Doador.criarEPublicarProduto('Cadeira', 'Cadeira de escritório', '2022-11-20', 'Móveis', 'Rio de Janeiro', True, 1, 2)
if computador:
    print("Produto criado e publicado com sucesso.")
    input()
buscarProduto('Pc')
input()
realizarDoacao(persistencia.get_produtos_disponiveis()[1], persistencia.get_usuarios()[1][0], persistencia.get_usuarios()[2][1], 1)
persistencia.get_usuarios()[1][0].realizarComentario(persistencia.get_produtos_disponiveis()[1])
input()
checarComentarios(1)