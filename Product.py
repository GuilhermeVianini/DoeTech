class Product:
    def __init__(self, product_name:str, description:str, fabrication_date:str, genre:str, location:str, new_product:bool, product_id:int, quantity:int, doador_id:int):
        self.name = product_name
        self.description = description
        self.fabrication_date = fabrication_date
        self.genre = genre
        self.location = location
        self.new_product = new_product
        self.product_id = product_id
        self.quantity = quantity
        self.doador_id = doador_id
        self.comments = {}
        