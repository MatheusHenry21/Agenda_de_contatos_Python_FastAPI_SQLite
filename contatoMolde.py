class Contato:
    def __init__(self, nome, celular, endereco):
        self.nome = nome
        self.celular = celular
        self.endereco = endereco
        self.favoritoCtt = False
        
    @staticmethod
    def numeroCelular(celular):
        if len(celular) == 10:
                return f"({celular[:2]})9{celular[2:6]}-{celular[6:]}"
        elif len(celular) == 11:
                return f"({celular[:2]}){celular[2:7]}-{celular[7:]}"
        else: 
            raise ValueError("Erro, digite 10 ou 11 digitos.")

class ContatoListar(Contato):
    def __init__(self, id, nome, celular, endereco, fav):
        self.id = id
        super().__init__(nome, celular, endereco)
        self.favoritoCtt = bool(fav)