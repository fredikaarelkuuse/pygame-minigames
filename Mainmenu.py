# Mängu valimise menüü - pygame
# Autorid: Mihkel Põldvere, Fredi Kaarel Kuuse
import pygame
import sys
from game1 import AimTraining
from game1 import resource_path
from mäng import tiksu
pygame.init()
FPS = pygame.time.Clock()

#Pildid
snap_1 = pygame.image.load(resource_path('sprites/snapshot.png'))
tutorial_1 = pygame.image.load(resource_path('sprites/tutorial1.png'))

snap_2 = pygame.image.load(resource_path('sprites/tiksuikoon.png'))
tutorial_2 = pygame.image.load(resource_path('sprites/tiksututorial.png'))

#Värvikoodid
RED = (255,0,50)
DRED = (200,0,30)
GREEN = (0,255,0)
GREEN2 = (20,220,50)
PBLUE = (60,120,180)
BLUE = (0,0,255)
YELLOW = (255,255,0)
YELLOW2 = (220,220,30)
BLACK = (0,0,0)
WHITE = (255,255,255)
OFFWHITE = (210,210,210)
GRAY = (180,180,180)
DGRAY = (150,150,150)

#teksti loomine
def CreateText(msg,font,fs,x,y,tc):
    Text = pygame.font.SysFont(font, fs)
    textSurf = Text.render(msg, True, tc)
    textRect = textSurf.get_rect()
    textRect.center = (x,y)
    screen.blit(textSurf, textRect)

#nupp
def button(msg,x,y,w,h,c,tc,highlight,dt = False,tegevus = None,m = None):
    mouse = pygame.mouse.get_pos()
    click = pygame.mouse.get_pressed()
    
    #kas kursor on objekti kohal
    if x+w > mouse[0] > x and y+h > mouse[1] > y:
        pygame.draw.rect(screen, highlight, (x, y, w, h))
        
        if m != None and tegevus != None:
            if x+w > m[0] > x and y+h > m[1] > y:
                tegevus()
    else:
        pygame.draw.rect(screen, c, (x, y, w, h))
    
    #teksti vari
    if dt == True:
        CreateText(msg, "Verdana", 30, x+(w/2)+1,y+(h/2)+1, BLACK)
    #tekst ise
    CreateText(msg, "Verdana", 30, x+(w/2) ,y+(h/2) ,tc)

#algne funktsioon mängu valimise nuppude jaoks
def gameselect(name,x,y,img = None, tegevus = None,m = None):
    mouse = pygame.mouse.get_pos()
    click = pygame.mouse.get_pressed()
    
    if x+250 > mouse[0] > x and y+250 > mouse[1] > y:
        pygame.draw.rect(screen, GREEN2, (x, y, 250, 250))
        
        if m != None and tegevus != None:
            if x+250 > m[0] > x and y+250 > m[1] > y:
                tegevus()
    else:
        pygame.draw.rect(screen, BLACK, (x, y, 250, 250))
        pygame.draw.rect(screen, OFFWHITE, (x+1, y+1, 248, 248))
    
    CreateText(name, "Verdana", 30, x+125 ,y-20 ,BLACK)
    if img == None:
        CreateText("Pilt", "Verdana", 30, x+125 ,y+125 ,WHITE)
    else:
        screen.blit(img,(x+1, y+1))
#info esimese mängu jaoks
def hoverinfo(n,x,y,sw,sh, img = None):
    mouse = pygame.mouse.get_pos()
    
    if x+50 > mouse[0] > x and y+50 > mouse[1] > y:
        pygame.draw.rect(screen, PBLUE, (x, y, 50, 50))
        pygame.draw.rect(screen, DGRAY, (sw/2-250, sh/2-175, 500, 275))
        CreateText(n, "Verdana", 28, sw/2 ,sh/2-150 ,BLACK)
        if img == None:
            CreateText("Midagi läks valesti", "Verdana", 28, sw/2 ,sh/2-50 ,BLACK)
        else:
            screen.blit(img,(sw/2-240, sh/2-125))
            
    else:
        pygame.draw.rect(screen, GRAY, (x, y, 50, 50))
    
    CreateText("?", "Verdana", 30, x+25 ,y+25 ,BLACK)
        

#kas pygame.init() asukohal on vahet?
#pygame.init()
screen = pygame.display.set_mode((960, 540))

#funktsioon 'mängi' nupu jaoks
def ValiMäng():
    MänguValik()
    Menüü = False
#funktsioon 'tagasi' nupu jaoks
def TagasiMenyysse():
    Menüü()

#sule mäng
def Quit():
    pygame.quit()
    sys.exit()
    
def game_aim():
    AimTraining()

def game_flappy():
    tiksu()

#Stardimenüü/peamenüü osa
def Menüü():
    Menüü = True

    while Menüü:
        clickpos = None
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                clickpos = event.pos
        
        #ekraani laius ja kõrgus
        width, height = screen.get_size()
        
        
        #joonista taust
        screen.fill(WHITE)
        
        #hiir
        mouse = pygame.mouse.get_pos()
        
        #nupud
        button("Mängi",width/2-80,height/2-160,160,80,GREEN2,WHITE,GREEN,True,ValiMäng,clickpos)
        #... nupuga midagi peale hakata
        button("...",width/2-80,height/2-40,160,80,YELLOW2,WHITE,YELLOW,True)
        button("Välju",width/2-80,height/2+80,160,80,RED,WHITE,BLACK,True,Quit,clickpos)
        
        #uuenda ekraanil toimuvat
        pygame.display.update()

#mängu valimine toimub siin
def MänguValik():
    MänguValik = True

    while MänguValik:
        clickpos = None
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                clickpos = event.pos
        
        #ekraani laius ja kõrgus
        width, height = screen.get_size()
        
        
        #joonista taust
        screen.fill(WHITE)
        
        #hiir
        mouse = pygame.mouse.get_pos()
        
        #nupud
        gameselect("Tähtajad kukuvad",width/2-300,height/2-125,snap_1, game_aim,clickpos)
        gameselect("Tiksu õpingud",width/2+50,height/2-125,snap_2, game_flappy,clickpos)
        hoverinfo("Tähtajad kukuvad",width/2-100,height/2+125,width,height,tutorial_1)
        hoverinfo("Tiksu õpingud",width/2+250,height/2+125,width,height, tutorial_2)
        button("Tagasi",25,height - 75,100,50,YELLOW2,WHITE,YELLOW,True,TagasiMenyysse,clickpos)
        
        #uuenda ekraanil toimuvat
        pygame.display.update()
        FPS.tick(60)
Menüü()