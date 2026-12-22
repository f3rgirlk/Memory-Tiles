from pygame import *
import random

init()
mixer.init()


ventana = display.set_mode((960, 540))
display.set_caption("Memory Tiles")

menu = image.load("imagenes/menu.png")
menu = transform.scale(menu, (960, 540))

fondo1 = image.load("imagenes/fondo_nivel1.png")
fondo1 = transform.scale(fondo1, (960, 540))

fondo2 = image.load("imagenes/fondo_nivel2.png")
fondo2 = transform.scale(fondo2, (960, 540))

fondo3 = image.load("imagenes/fondo_nivel3.png")
fondo3 = transform.scale(fondo3, (960, 540))

boton = image.load("imagenes/boton_rosa.png")
boton = transform.scale(boton, (260, 90))

piano = image.load("imagenes/piano.png")
piano = transform.scale(piano, (880, 293))

corazon = image.load("imagenes/corazon_roto.png")
corazon = transform.scale(corazon, (150, 150))

mascota = image.load("imagenes/mascota.png")
mascota = transform.scale(mascota, (150, 150))

vida1 = image.load("imagenes/nota_color1.png")
vida1 = transform.scale(vida1, (50, 50))
vida2 = image.load("imagenes/nota_color2.png")
vida2 = transform.scale(vida2, (50, 50))
vida3 = image.load("imagenes/nota_color3.png")
vida3 = transform.scale(vida3, (50, 50))


sonidodo = mixer.Sound("sonidos/do.wav")
sonidore = mixer.Sound("sonidos/re.wav")
sonidomi = mixer.Sound("sonidos/mi.wav")
sonidofa = mixer.Sound("sonidos/fa.wav")
sonidosol = mixer.Sound("sonidos/sol.wav")
sonidola = mixer.Sound("sonidos/la.wav")
sonidosi = mixer.Sound("sonidos/si.wav")


morado = (80, 30, 90)
rosa = (255, 120, 170)
rosapalido = (255, 235, 245)


pantalla = "menu"
jugando = True


nivel = 1
tiempo = 700    
pausa = 300     
meta = 6       
notas = ["do", "re", "mi", "fa", "sol", "la", "si"]
teclas = ["do", "re", "mi", "fa", "sol", "la", "si", "do", "re", "mi", "fa", "sol", "la", "si"]
secuencia = []
turno = 0
vidas = 3
mensaje = ""



def escribir(texto, tamano, color, x, y):
    letra = font.Font(None, tamano)
    imagen = letra.render(texto, True, color)
    ventana.blit(imagen, (x, y))



def ponerfondo():
    if nivel == 1:
        ventana.blit(fondo1, (0, 0))
    if nivel == 2:
        ventana.blit(fondo2, (0, 0))
    if nivel == 3:
        ventana.blit(fondo3, (0, 0))



def agregarnota():
    numero = random.randint(0, 6)
    secuencia.append(notas[numero])


def ponermenu():
    ventana.blit(menu, (0, 0))
    escribir("Memory Tiles", 110, rosa, 240, 120)
    ventana.blit(boton, (350, 330))
    escribir("Comenzar", 50, morado, 395, 360)



def ponernivel(texto, luz):
    ponerfondo()
    escribir("Nivel " + str(nivel), 60, morado, 400, 20)
    ventana.blit(piano, (40, 170))
    escribir(texto, 45, morado, 40, 485)

    
    if luz >= 0:
        izquierda = 82 + luz * 57
        draw.rect(ventana, rosa, (izquierda + 3, 358, 51, 67))

   
    if vidas >= 1:
        ventana.blit(vida1, (20, 20))
    if vidas >= 2:
        ventana.blit(vida2, (80, 20))
    if vidas >= 3:
        ventana.blit(vida3, (140, 20))



def ponerperdiste():
    ponerfondo()
    draw.rect(ventana, morado, (224, 64, 512, 412))
    draw.rect(ventana, rosapalido, (230, 70, 500, 400))
    ventana.blit(corazon, (405, 85))
    escribir("Perdiste", 80, morado, 365, 245)
    escribir("Intentalo de nuevo", 45, morado, 315, 310)
    ventana.blit(boton, (350, 365))
    escribir("Reintentar", 45, morado, 395, 395)



def ponerganaste():
    ponerfondo()
    draw.rect(ventana, morado, (224, 64, 512, 412))
    draw.rect(ventana, rosapalido, (230, 70, 500, 400))
    ventana.blit(mascota, (405, 85))
    escribir("¡Felicidades!", 70, morado, 330, 240)
    escribir("¡Ganaste!", 50, morado, 395, 300)
    ventana.blit(boton, (350, 365))

    
    if nivel == 1:
        escribir("Pasar a nivel 2", 38, morado, 378, 397)
    if nivel == 2:
        escribir("Pasar a nivel 3", 38, morado, 378, 397)
    if nivel == 3:
        escribir("Ir al menu", 45, morado, 395, 395)



def sonar(nota):
    if nota == "do":
        sonidodo.play()
    if nota == "re":
        sonidore.play()
    if nota == "mi":
        sonidomi.play()
    if nota == "fa":
        sonidofa.play()
    if nota == "sol":
        sonidosol.play()
    if nota == "la":
        sonidola.play()
    if nota == "si":
        sonidosi.play()



def tocar():
    ponernivel("Escucha...", -1)
    display.update()
    time.delay(600)

    for nota in secuencia:
        
        luz = 0
        if nota == "re":
            luz = 1
        if nota == "mi":
            luz = 2
        if nota == "fa":
            luz = 3
        if nota == "sol":
            luz = 4
        if nota == "la":
            luz = 5
        if nota == "si":
            luz = 6

       
        ponernivel("Escucha...", luz)
        display.update()
        sonar(nota)
        time.delay(tiempo)

        
        ponernivel("Escucha...", -1)
        display.update()
        time.delay(pausa)



mixer.music.load("sonidos/musica_menu.mp3")
mixer.music.play(-1)


while jugando == True:

    
    clic = False
    for evento in event.get():
        if evento.type == QUIT:
            jugando = False
        if evento.type == MOUSEBUTTONDOWN:
            clic = True

   
    posicion = mouse.get_pos()
    x = posicion[0]
    y = posicion[1]

    if clic == True and pantalla == "menu" and x > 350 and x < 610 and y > 330 and y < 420:
        clic = False
        pantalla = "juego"
        mixer.music.stop()

       
        agregarnota()
        turno = 0
        tocar()
        mensaje = "Tu turno"


    numero = -1
    if clic == True and pantalla == "juego" and y > 225 and y < 425:
        for i in range(14):
            izquierda = 82 + i * 57
            derecha = izquierda + 57
            if x > izquierda and x < derecha:
                numero = i

   
    if numero >= 0:
        notatocada = teclas[numero]
        sonar(notatocada)

        
        ponernivel("Tu turno", numero)
        display.update()
        time.delay(250)

        
        if notatocada == secuencia[turno]:
            turno = turno + 1

        else:
            vidas = vidas - 1
            turno = 0

           
            if vidas == 0:
                pantalla = "perdiste"
                mixer.music.load("sonidos/musica_perder.mp3")
                mixer.music.play()

           
            if vidas > 0:
                time.delay(800)
                tocar()
                mensaje = "Tu turno"

  
    if numero >= 0 and pantalla == "juego" and turno == len(secuencia) and len(secuencia) >= meta:
        pantalla = "ganaste"
        mixer.music.load("sonidos/musica_ganar.mp3")
        mixer.music.play()

   
    if numero >= 0 and pantalla == "juego" and turno == len(secuencia) and len(secuencia) < meta:
        time.delay(800)
        agregarnota()
        if nivel == 3:
            agregarnota()
        turno = 0
        tocar()
        mensaje = "Tu turno"

    
    if clic == True and pantalla == "perdiste" and x > 350 and x < 610 and y > 365 and y < 455:
        clic = False
        mixer.music.stop()
        vidas = 3
        secuencia = []
        turno = 0
        pantalla = "juego"

        agregarnota()
        if nivel == 3:
            agregarnota()
        tocar()
        mensaje = "Tu turno"

    if clic == True and pantalla == "ganaste" and x > 350 and x < 610 and y > 365 and y < 455:
        clic = False
        mixer.music.stop()
        vidas = 3
        secuencia = []
        turno = 0

      
        if nivel == 1:
            nivel = 2
            tiempo = 350
            pausa = 120
            meta = 8
            pantalla = "juego"
            agregarnota()
            tocar()
            mensaje = "Tu turno"


        elif nivel == 2:
            nivel = 3
            tiempo = 200
            pausa = 60
            meta = 12
            pantalla = "juego"
            agregarnota()
            agregarnota()
            tocar()
            mensaje = "Tu turno"

        
        else:
            nivel = 1
            tiempo = 700
            pausa = 300
            meta = 6
            pantalla = "menu"
            mixer.music.load("sonidos/musica_menu.mp3")
            mixer.music.play(-1)

   
    if pantalla == "menu":
        ponermenu()

    if pantalla == "juego":
        ponernivel(mensaje, -1)

    if pantalla == "perdiste":
        ponerperdiste()

    if pantalla == "ganaste":
        ponerganaste()

    display.update()
    time.delay(30)

quit()
