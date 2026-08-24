import pygame
from scripts.cano import Cano
from scripts.jogador import jogador
from scripts.interfaces import Texto
from scripts.interfaces import Botao

class Partida:
    
    def __init__(self, tela):
        self.tela = tela
        self.jogador = jogador(tela, 100, 100)
        self.cano = Cano(tela)
        self.estado = "partida"
        
        self.pontosvalor = 0
        self.contador = 0
        self.pontosTexto = Texto(tela, f"Pontos: {self.pontosvalor}", 30, (255, 255, 255), 10, 10)
                
    def atualizar(self):
        self.estado = "partida"
        self.jogador.atualizar()
        self.cano.atualizar()
        
        self.jogador.desenhar()
        self.cano.desenhar()
        
        self.contador += 1
        if self.contador >= 60:
            self.pontosvalor += 1
            self.contador = 0
            self.pontosTexto.atualizarTexto(f"Pontos: {self.pontosvalor}")
            
        self.pontosTexto.desenhar()
            
        if self.cano.detectarColisao(self.jogador.getRect()):
            self.estado = "menu"
            self.jogador.posicao = [100, 100]
            self.cano.x = self.tela.get_width()
            
            self.pontosvalor = 0        
        self.jogador.desenhar()
        self.cano.desenhar()
        return self.estado
        
class Menu:
    def __init__(self, tela):
        self.tela = tela
        self.estado = "menu"
        self.titulo = Texto(tela, "Flappy Bird", 50, (255, 255, 255), 200, 150)
        self.botao_Jogar = Botao(tela, "Jogar", 30, (0, 255, 0), 250, 250)
    def atualizar(self):
        self.estado = "menu"
        self.titulo.desenhar()
        self.botao_Jogar.desenhar()
        
        if self.botao_Jogar.get_click():
            self.estado = "partida"
        
        return self.estado     