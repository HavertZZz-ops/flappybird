import pygame

class Texto:
    def __init__(self, tela, texto, tamanho, cor, x, y):
        self.tela = tela
        self.texto = texto
        self.tamanho = tamanho
        self.cor = cor
        self.posicao = (x, y)
        self.fonte = pygame.font.Font(None, tamanho)
        
        pygame.font.init()
        self.fonte = pygame.font.Font(None, self.tamanho)
        self.imagemTexto = self.fonte.render(self.texto, True, self.cor)
        
    def desenhar(self):
        self.tela.blit(self.imagemTexto, self.posicao)
        
    def atualizarTexto(self, novoTexto):
        self.imagemTexto = self.fonte.render(novoTexto, False, self.cor)

class Botao:
    def __init__(self, tela, texto, tamanho, corFundo, x, y):
        self.tela = tela
        self.texto = Texto(tela, texto, tamanho, (255, 255, 255), x, y)
        self.corFundo = corFundo
        self.posicao = (x, y)
        
    def desenhar(self):
        
        rect = pygame.Rect(self.posicao,self.texto.imagemTexto.get_size())        
    
        pygame.draw.rect(self.tela, self.corFundo, rect)
        
        self.texto.desenhar()
        
    def get_click(self):
        posicaoMouse = pygame.mouse.get_pos()
        rect = pygame.Rect(self.posicao,self.texto.imagemTexto.get_size())
        if rect.collidepoint(posicaoMouse):
            return True
        else:
            return False
        
        