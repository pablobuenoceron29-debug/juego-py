#juego
import pygame #Importamos la libreria pygame
import constantes #Donde importamos la medidas que tenemos en otro py para no sea tediciono cambiar alguna variable 
from Personaje import Personaje

pygame.init() #Introducion con la veriable pygame para iniciar la pantalla 

window = pygame.display.set_mode((constantes.broad, constantes.high)) #Pantalla del juego con las medidas que nostros pusimos 

pygame.display.set_caption("Uribito") #Nombre de la pantalla del juego que nosotrso ponemos 

def escalar_img(image, scala):
    w = image.get_width()
    h = image.get_height()
    new_image = pygame.transform.scale(image, (w*scala, h*scala))
    return new_image

animacion = []
for i in range(7):
    img = pygame.image.load(f"assets//imagens//characters//player//Player_{i}.png")
    img = escalar_img(img, constantes.scala_player)
    animacion.append(img)

Jugador = Personaje(50,50, animacion) #Las coordenadas donde quiero este el persoje

#Varibles para controlar movimiento del personaje en todas las direcciones 

mover_arriba = False 
mover_abajo = False
mover_izquierda = False
mover_derecha = False

#controlar el tiempo movimineto del personaje
reloj = pygame.time.Clock()

run = True #Bucle del juego donde run es la pantalla mientras sea verdadero
while run: #Ciclo 

    #Vamos hacer reloj corra 60 FPS
    reloj.tick(constantes.FPS)

    window.fill(constantes.color_BG) #Ventana del juego con el color que le pusimos

    #Calcular movimiento del jugador
    delta_x = 0
    delta_y = 0

    #Verificamos qué teclas están presionadas y ajustamos el movimiento

    if mover_derecha == True: 
        delta_x = constantes.velocidad
    if mover_izquierda == True:
        delta_x = -constantes.velocidad
    if mover_arriba == True:
        delta_y = -constantes.velocidad
    if mover_abajo == True:
        delta_y = constantes.velocidad

    #Mover al personaje 
    Jugador.movimiento(delta_x, delta_y)

    Jugador.update()

    Jugador.dibujar(window)  #Que aparezca en la pantalla del juego el persoanje 

    for event in pygame.event.get(): #Evento Ciclo con la pantalla del juego 
        if event.type == pygame.QUIT: #Condicion del juego con la pantalla donde QUIT es para cerrar
            run = False #Donde run termina siendo falso 

        if event.type == pygame.KEYDOWN: #Creamos un evento donde se pueda mover el personaje con las teclas indicadas
            if event.key == pygame.K_a:
                mover_izquierda = True
            if event.key == pygame.K_d:
                mover_derecha = True
            if event.key == pygame.K_w:
                mover_arriba = True
            if event.key == pygame.K_s:
                mover_abajo = True

    #Creamos un nuevo evento para que el personaje pare

        if event.type == pygame.KEYUP: #Creamos otro evento donde si deja tocar la tecla el personaje ya no se mueve 
            if event.key == pygame.K_a:
                mover_izquierda = False
            if event.key == pygame.K_d:
                mover_derecha = False
            if event.key == pygame.K_w:
                mover_arriba = False
            if event.key == pygame.K_s:
                mover_abajo = False


    pygame.display.update() #La actualizacion datos del juego 

pygame.QUIT() #Se cierrra la pantalla del juego 