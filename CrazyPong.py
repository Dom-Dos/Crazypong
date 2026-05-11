# Importieren der Pygame-Bibliothek
import random
import pygame, math
import time
import os 
import sys


def resource_path(relative_path):
    """ Holt den absoluten Pfad zur Ressource, passend für Dev und PyInstaller """
    try:
        # PyInstaller erstellt einen temporären Ordner und speichert den Pfad in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

# Nutze die Funktion für deine Sounddatei:
sound_file = resource_path("pinggamesound.mp3")




STOP_EVENT = pygame.USEREVENT + 1

def set_random_timer():
    
    delay = random.randint(5000, 10000)
    pygame.time.set_timer(STOP_EVENT, delay)



# initialisieren von pygame
pygame.init()
pygame.mixer.init()
# genutzte Farbe
ORANGE  = ( 255, 140, 0)
ROT     = ( 255, 0, 0)
GRUEN   = ( 0, 255, 0)
SCHWARZ = ( 0, 0, 0)
WEISS   = ( 255, 255, 255)

FENSTERBREITE = 640
FENSTERHOEHE = 480

# Fenster öffnen
screen = pygame.display.set_mode((FENSTERBREITE, FENSTERHOEHE))

# Titel für Fensterkopf
pygame.display.set_caption("Crack Pong")
#musik einrichten
pygame.mixer.music.load(sound_file)
pygame.mixer.music.play(-1,0.0)

# solange die Variable True ist, soll das Spiel laufen
spielaktiv = True

# Bildschirm Aktualisierungen einstellen
clock = pygame.time.Clock()

# Definieren der Variablen/Konstanten
ballpos_x = FENSTERBREITE // 2
ballpos_y = FENSTERHOEHE // 2

BALL_DURCHMESSER = 20


bewegung_ball_x = 4
bewegung_ball_y = 4
bewegung_ball_x_standard = 3
bewegung_ball_y_standard = 3

#Zähler
ballwechsel = 0
# Spielfiguren festlegen
spielfigur_1_x= 20
spielfigur_1_y= 20
spielfigur_1_bewegung = 0

spielfigur_2_x = FENSTERBREITE - (2 * 20)
spielfigur_2_y = 20
spielfigur_2_bewegung = 0

schlaegerhoehe = 60
#Funktion Farbwechsel
FARBE = WEISS
FARBE2 = None
def farbwechsel():
    global FARBE
    if FARBE == WEISS:
        FARBE=ORANGE
    elif FARBE == ORANGE:
        FARBE=ROT
    elif FARBE == ROT:
        FARBE=GRUEN
    else:
        FARBE=WEISS
    return FARBE

first_time = True
second_time = True
third_time = True

set_random_timer()     
eventsprung = ""

#Menü
menü = True
while menü:
    for event in pygame.event.get():
        if event.type == pygame.QUIT or event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            menü = False
            spielaktiv = False
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            menü = False

    screen.fill(SCHWARZ)
    font = pygame.font.SysFont(None, 30)
    text1 = font.render("Drücke Leertaste zum Starten", True, ROT)
    text2 = font.render("Spieler 1 (Links) : W > Hoch , S > Runter", True, WEISS)
    text3 = font.render("Spieler 2 (Rechts) : Pfeiltaste > Hoch  , Pfeiltaste > Runter ", True, WEISS)
    screen.blit(text1, [50, FENSTERHOEHE // 2 - 50])     
    screen.blit(text2, [50, FENSTERHOEHE // 2 + 20])     
    screen.blit(text3, [50, FENSTERHOEHE // 2 + 50])     
    pygame.display.flip()
    
# Schleife Hauptprogramm
while spielaktiv:
    # Überprüfen, ob Nutzer eine Aktion durchgeführt hat
    for event in pygame.event.get():
        if event.type == pygame.QUIT or event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            spielaktiv = False

        elif event.type == pygame.KEYDOWN:
            print('Gedrückt')
            if event.key == pygame.K_UP:
                print('Oben')
                spielfigur_2_bewegung = -6
            elif event.key == pygame.K_DOWN:
                print('Unten')
                spielfigur_2_bewegung = 6    
            elif event.key == pygame.K_w:
                print("Spieler 2 hat w für hoch gedrückt")
                spielfigur_1_bewegung = -6
            elif event.key == pygame.K_s:
                print("Spieler 2 hat s für runter gedrückt")
                spielfigur_1_bewegung = 6


        #Zum Stoppeen der Spielerbewegung
        if event.type == pygame.KEYUP:
            print('Taste losgelassen')

            if event.key == pygame.K_UP or event.key == pygame.K_DOWN:
                spielfigur_2_bewegung = 0           

            elif event.key == pygame.K_w or event.key == pygame.K_s:
                print("Spieler 1 stoppt bewegung")
                spielfigur_1_bewegung = 0    

                    



        # Zum Stoppen der Bewegung des Balls
        if event.type == STOP_EVENT:
            print("Ballbewegung gestoppt")
            if 200 <= ballpos_x <= 540 and 100 <= ballpos_y <= 300:
                halter_x = bewegung_ball_x
                halter_y = bewegung_ball_y
                bewegung_ball_x = 0
                bewegung_ball_y = 0
                zufallsprung_x = random.randint(-50, 50)
                zufallsprung_y = random.randint(-50, 50)
                ballpos_x += zufallsprung_x
                ballpos_y += zufallsprung_y
                eventsprung = "Warp"
                sprung = eventsprung
                font = pygame.font.SysFont(None, 70)
                if FARBE == WEISS:
                    FARBE2=ORANGE
                elif FARBE == ORANGE:
                    FARBE2=ROT
                elif FARBE == ROT:
                    FARBE2=GRUEN
                else:
                    FARBE2=WEISS
                        
                textsprung = font.render(sprung, True, FARBE2)
                screen.blit(textsprung, [ballpos_x, ballpos_y-20])     
                pygame.display.flip()
                pygame.time.set_timer(STOP_EVENT, 0)
                time.sleep(1)
                sprung = eventsprung
                font = pygame.font.SysFont(None, 70)
                textsprung = font.render(sprung, True, FARBE2)
                screen.blit(textsprung, [ballpos_x, ballpos_y-20])     
                set_random_timer()
                pygame.display.flip()
                eventsprung = ""
                bewegung_ball_x = halter_x
                bewegung_ball_y = halter_y

                # Starte den Timer erneut mit einer neuen zufälligen Zeit


    # Spiellogik hier integrieren
    #abseits des balls
    if ballpos_x <= 0:
        print("Spieler 2 gewinnt")
        ballpos_x = FENSTERBREITE // 2
        ballpos_y = FENSTERHOEHE // 2
        ballwechsel = 0
        schlaegerhoehe = 60
        


# RECHTS -> Spieler 1 bekommt Punkt
    if ballpos_x >= FENSTERBREITE - BALL_DURCHMESSER:
        print("Spieler 1 gewinnt")
        ballpos_x = FENSTERBREITE // 2
        ballpos_y = FENSTERHOEHE // 2
        ballwechsel = 0
        schlaegerhoehe = 60

    # Bewegung Spieler 1 nach oben und unten
    if spielfigur_1_bewegung != 0:
        spielfigur_1_y += spielfigur_1_bewegung
    #Grenzen spielfigur1
    if spielfigur_1_y < 0:
        spielfigur_1_y = 0    

    if spielfigur_1_y > FENSTERHOEHE - schlaegerhoehe:
        spielfigur_1_y = FENSTERHOEHE - schlaegerhoehe    
    # Bewegung Spieler 2 nach oben und unten

    if spielfigur_2_bewegung != 0:
        spielfigur_2_y += spielfigur_2_bewegung

    if spielfigur_2_y < 0:
        spielfigur_2_y = 0

    if spielfigur_2_y > FENSTERHOEHE - schlaegerhoehe:
        spielfigur_2_y = FENSTERHOEHE - schlaegerhoehe
    # Spielfeld löschen
    screen.fill(SCHWARZ)

    # Spielfeld/figuren zeichnen
    ball = pygame.draw.ellipse(screen, FARBE, [ballpos_x, ballpos_y, BALL_DURCHMESSER, BALL_DURCHMESSER])
    player1 = pygame.draw.rect(screen,FARBE,[spielfigur_1_x,spielfigur_1_y,20,schlaegerhoehe])
    player2 = pygame.draw.rect(screen,FARBE,[spielfigur_2_x,spielfigur_2_y,20,schlaegerhoehe])

    # bewegen des Kreises
    ballpos_x += bewegung_ball_x
    ballpos_y += bewegung_ball_y

    
   
    if ballpos_x <= 0 or ballpos_x >= FENSTERBREITE - BALL_DURCHMESSER:
        bewegung_ball_x = bewegung_ball_x * -1
    
    if ballpos_y <= 0 or ballpos_y >= FENSTERHOEHE - BALL_DURCHMESSER:
        bewegung_ball_y *= -1

      # if ball.colliderect(player1):
    if player1.colliderect(ball):
        print("Zusammenstoß P1")
        bewegung_ball_x = bewegung_ball_x * -1
        ballpos_x = 40
        ballwechsel += 1
        FARBE =farbwechsel()
        if schlaegerhoehe >= 5:
            schlaegerhoehe -= 2

    if player2.colliderect(ball):
        print("Zusammenstoß P2")
        bewegung_ball_x = bewegung_ball_x * -1
        ballpos_x = 570
        ballwechsel += 1
        FARBE =farbwechsel()
        if schlaegerhoehe >= 5:
            schlaegerhoehe -= 3

   

    ausgabetext = "Ballwechsel: " + str(ballwechsel)
    font = pygame.font.SysFont(None, 70)
    text = font.render(ausgabetext, True, FARBE)
    screen.blit(text, [130, 10])      


      #schrumpfen des Balls
    if ballwechsel >= 30 and third_time == True:
        BALL_DURCHMESSER = 5
        #third_time = False
    elif ballwechsel >= 20 and second_time == True:
        #second_time = False
        BALL_DURCHMESSER = 10    
    elif ballwechsel >= 10 and first_time == True:
        BALL_DURCHMESSER = 15 
        #first_time = False
    elif ballwechsel >10 :
        BALL_DURCHMESSER = 20
        #first_time = True
        #second_time = True
        #third_time = True
    # Fenster aktualisieren
    
    if ballwechsel == 0:
        BALL_DURCHMESSER = 20
    pygame.display.flip()

    

    # Refresh-Zeiten festlegen
    clock.tick(60)

pygame.quit()
quit()