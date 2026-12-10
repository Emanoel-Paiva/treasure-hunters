import random


class Personagem():
    def __init__(self):
        self.nome = None
        self.vida = None
        self.vida_max = None
        self.pontos_poder = None
        self.pontos_poder_max = None
        self.especie = None
        self.beries = None
        self.fruta = None
        self.velocidade = None
        self.bando = None
        self.multiplicador_critico = None
        self.taxa_crítico = None
        self.inventario = {}
        self.ataques = {}

    def esta_vivo(self):
        if self.vida > 0:
            return True
        else:
            return False

    def receber_dano(self, dano):
        self.vida -= dano

    def atacar(self, dano, alvo):
        alvo.receber_dano(dano)


class Pirata(Personagem):
    def __init__(self):
        super().__init__()

class Marinheiro(Personagem):
    def __init__(self):
        super().__init__()