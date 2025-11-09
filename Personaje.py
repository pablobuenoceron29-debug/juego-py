#Personaje 
import pygame #Importancion bibloteca pygame 
import constantes #Importancion de constantes 

class Personaje(): #Creamos una clase personaje 
    def __init__(self, x, y, animacion): #Creamos una variable de inicio con self que seran nuestra coordenadas x, y
        self.filp = False
        self.animacion = animacion
        #animacion del personaje cada cambio del 0 al 6
        self.frame_index = 0
        #se guarda el tiempo de ejecucion del juego
        self.update_time = pygame.time.get_ticks()
        self.image = animacion[self.frame_index]
        self.shape = pygame.Rect(0,0, constantes.broad_personaje, constantes.high_personaje) #La posicion donde estara nuestro persoanje con las medidas 
        self.shape.center = (x,y) #Posicion donde estara el persoje 

    def movimiento(self, delta_x, delta_y): #Craemos la variablede moviemiento 

        if delta_x < 0:
            self.filp = True
        if delta_x > 0:
            self.filp = False

        self.shape.x = self.shape.x + delta_x #Forma del personaje del eje x
        self.shape.y = self.shape.y + delta_y #Forma del personaje del eje y

    def update(self):
        cooldown_animacion = 100
        self.image = self.animacion[self.frame_index]
        if pygame.time.get_ticks() - self.update_time >= cooldown_animacion:
            self.frame_index = self.frame_index + 1
            self.update_time = pygame.time.get_ticks()
        if self.frame_index >= len(self.animacion):
            self.frame_index = 0

    def dibujar(self, interfaz): #Creamos la variable de dibujar nuestro personaje 
        image_flip = pygame.transform.flip(self.image, self.filp, False)
        interfaz.blit(image_flip, self.shape)
        #pygame.draw.rect(interfaz, constantes.color_personaje, self.shape, width=1) #Se llama pygame para mostrar nuestro personaje en la interfaz con el color que nostros pusimos 
