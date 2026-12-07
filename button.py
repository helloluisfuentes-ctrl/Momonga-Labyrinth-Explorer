import pygame
#================================================================================================================================
#       class buttons, tkinter no tiene botones integrados :(
# creditos: Coding With Russ (youtube)
#================================================================================================================================

class Button:
    def __init__(self, x, y, image, scale):
        
        width = image.get_width() #controla la escala de la imagen
        height = image.get_height()
        self.image = pygame.transform.scale(image,(int(width*scale), int(height*scale))) 
        
        self.image = image
        self.rect = self.image.get_rect()# obtiene el rectangulo que representa la imagen
        
        self.rect.topleft = (x,y) #asigna la posicion al rectangulo
        
        self.clicked = False #para que cuente como un solo click
        
    def draw(self, surface):
        action = False
        
        pos = pygame.mouse.get_pos() #obtener posicion del mouse
        
        if self.rect.collidepoint(pos): #si el mouse esta dentro del rectangulo que contiene el boton
            if pygame.mouse.get_pressed()[0] == 1 and self.clicked == False: # si el click izquierdo es apretado
                self.clicked = True
                action = True
        if pygame.mouse.get_pressed()[0] == 0:
            self.clicked = False
                
        surface.blit(self.image,(self.rect.x, self.rect.y)) #dibujar el boton
        
        return action # retorna un booleano que permite hacer un if