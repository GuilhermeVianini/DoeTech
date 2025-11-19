class Persistency:
    
    instance = None

    @classmethod
    def get_instance(Persistency):
        if Persistency.instance:
            Persistency.instance = Persistency()
        return Persistency.instance
    
    def __init__(self):
        self.produtos_disponiveis = {}
        self.produtos_doados = {}
        self.lista_usuarios = {}
    
    def listar_usuarios(self):
        return self.lista_usuarios
    
    def get_produtos_doados(self):
        return self.produtos_doados
    
    def get_produtos_disponiveis(self):
        return self.produtos_disponiveis
    
    def set_novo_produto(self, id:int, produto:object):
        self.produtos_disponiveis[id] = produto

    def set_produto_doados(self, id:int, quantidade:int):
        self.produtos_doados[id] = quantidade

    def set_quantidade_disponiveis(self, id:int, quantidade:int):
        if id in self.produtos_disponiveis:
            self.produtos_disponiveis[id].quantity += quantidade
        else:
            print("Produto não encontrado.")
    
    def set_quantidade_doados(self, id:int, quantidade:int):
        self.produtos_doados[id] += quantidade
    
    def set_novo_user(self, id:int, ong:object, doador:object):
        self.lista_usuarios[id] = (ong, doador)