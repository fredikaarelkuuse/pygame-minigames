# Mäng 1 - pygame
# Autorid: Mihkel Põldvere, Fredi Kaarel Kuuse
import pygame
import random
import sys, os

# ekraani suurus, skoori ja elude algväärtused
screen = pygame.display.set_mode((1000, 800), pygame.RESIZABLE)
score = 0
lives = 3
aimtraining = False
fail = "rekordid.txt" #Rekordite fail

#pilt
def resource_path(relative_path):
    if hasattr(sys, 'frozen'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(relative_path)

#pildid
sprite_jook = pygame.image.load(resource_path('sprites/täpsusmäng/dieselenergy.png'))
sprite_trahv = pygame.image.load(resource_path('sprites/täpsusmäng/fine1.png'))
sprite_lisa = pygame.image.load(resource_path('sprites/täpsusmäng/lisapunkt.png'))
sprite_tht = pygame.image.load(resource_path('sprites/täpsusmäng/thtaeg.png'))
sprite_kt = pygame.image.load(resource_path('sprites/täpsusmäng/kt.png'))
sprite_eksam = pygame.image.load(resource_path('sprites/täpsusmäng/korda.png'))
sprite_kodu = pygame.image.load(resource_path('sprites/täpsusmäng/kodutöö.png'))
sprite_projekt = pygame.image.load(resource_path('sprites/täpsusmäng/projekt.png'))


#värvid
RED = (255,0,50)
DRED = (200,0,30)
GREEN = (0,255,0)
GREEN2 = (20,220,50)
BLUE = (0,0,255)
YELLOW = (255,255,0)
YELLOW2 = (220,220,30)
BLACK = (0,0,0)
WHITE = (255,255,255)
GRAY = (192, 192, 192)

#Nende alusel muutub mäng raskemaks
milestone1 = False
milestone2 = False
milestone3 = False
milestone4 = False

#sihtmärgid, oleks saanud klasse kasutada, mis parandaks loetavust, kuid ei näinud praeguse koodi ümber kirjutamiseks erilist vajadust
#kui tahta lõpmata muutuvaks teha siis oleks vaja klasse kasutada
targets = {}

#teksti loomine
def CreateText(msg,font,fs,x,y,tc):
    Text = pygame.font.SysFont(font, fs)
    textSurf = Text.render(msg, True, tc)
    textRect = textSurf.get_rect()
    textRect.center = (x,y)
    screen.blit(textSurf, textRect)

#nupu loomine
def button(msg,x,y,w,h,c,tc,highlight,dt = False,tegevus = None,m = None):
    mouse = pygame.mouse.get_pos()
    #click = pygame.mouse.get_pressed()
    
    if x+w > mouse[0] > x and y+h > mouse[1] > y:
        pygame.draw.rect(screen, highlight, (x, y, w, h))
        
        #if click[0] == 1 and tegevus != None:
        #    tegevus()
        if m != None and tegevus != None:
            if x+w > m[0] > x and y+h > m[1] > y:
                tegevus()
    else:
        pygame.draw.rect(screen, c, (x, y, w, h))
    
    #teksti vari
    if dt == True:
        CreateText(msg, "Verdana", 30, x+(w/2)+1,y+(h/2)+1, BLACK)
    CreateText(msg, "Verdana", 30, x+(w/2) ,y+(h/2) ,tc)

#sihtmärgi joonistamine
def item(x,y,w,h,color,hcolor,p,m = None,image=None):
    mouse = pygame.mouse.get_pos()
    
    #kas kursor on objekti kohal
    if x+w > mouse[0] > x and y+h > mouse[1] > y:
        if image != None:
            screen.blit(image,(x, y))
        else:
            pygame.draw.rect(screen, hcolor, (x, y, w, h))
        
        if m != None and p != None:
            if x+w > m[0] > x and y+h > m[1] > y:
                reset_target(p)
    else:
        if image != None:
            screen.blit(image,(x, y))
        else:
            pygame.draw.rect(screen, color, (x, y, w, h))

#sihtmärgi 'resetimine' kui sellele pihta saadakse
def reset_target(t):
    global score
    global lives
    offset = 0
    
    #punktid ja elud
    score += targets[t]["Value"]
    if targets[t]["Lifesaver"] > 1:
        lives += 1
        #targets[t]["Speed"] = 0
        offset = 2000
    elif targets[t]["Lifesaver"] < 0:
        lives -= 1
        offset = 1000

    
    #targets[t]["Idle"] = True
    targets[t]["Location"] = [random.randint(70, screen.get_size()[0] - 70),-targets[t]["Size"][1] - offset]
    
# skoori salvestamine
def salvesta_skoor(s):
    global fail
    if os.path.isfile(fail): #Kui see eksisteerib
        with open(fail) as loe:
            sisu = loe.readlines()
            rekord = int(sisu[0].strip())

        if s > rekord: #Kui tegemist on uue rekordiga, siis kirjutame selle üle (selle mängu rekord on alati esimesel real)
            rekord = s

            sisu[0] = str(s) + "\n"
            with open(fail, "w") as kirjuta:
                kirjuta.writelines(sisu)
            return s
        else:
            return rekord
    else:
        with open(fail, "w") as f:
            f.write(str(s) + "\n")
            f.write("0")
        return s
        

pygame.init()
#screen = pygame.display.set_mode((1000, 800), pygame.RESIZABLE)

#tagasi menüüsse
def backtomenu():
    global aimtraining
    global targets
    targets.clear()
    aimtraining = False

#peafunktsioon
def AimTraining():
    #globaalsed muutujad
    global aimtraining
    aimtraining = True
    global targets
    global score
    global lives
    global fail
    global milestone1
    global milestone2
    global milestone3
    global milestone4
    
    #muutujate algväärtustamine
    score = 0
    lives = 3
    milestone1 = False
    milestone2 = False
    milestone3 = False
    milestone4 = False
    
    #algsed sihtmärgid
    targets["easy1"] = {"Value": 3, "Speed": 0.2, "Size": [100,60], "Location": [-100,-100], "Color": GREEN2, "HCOLOR": GREEN, "Lifesaver": 0, "Type": "kodutöö"}
    targets["medium1"] = {"Value": 5, "Speed": 0.4, "Size": [76,76], "Location": [-100,-100], "Color": YELLOW2, "HCOLOR": YELLOW, "Lifesaver": 0, "Type": "kt"}
    targets["hard1"] = {"Value": 1, "Speed": 0.3, "Size": [16,16], "Location": [-100,-100], "Color": RED, "HCOLOR": BLACK, "Lifesaver": 1, "Type": "lisa"}

    
    #reseti sihtmärgid enne mängu
    for target in targets:
        reset_target(target)
    score = 0
    while aimtraining:
        clickpos = None
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                clickpos = event.pos
        
        width, height = screen.get_size()
        #joonista taust
        screen.fill(WHITE)
        
        #implementeerida miinuspunkti lisamine möödavajutuse eest
        
        #sihtmärgite haldus
        if lives > 0:
            for target in targets:
                # legacy kood, hiljem eemaldada
                #if targets[target]["Idle"]:
                    #test väärtused, hiljem muuta
                    #targets[target]["Location"] = [random.randint(25, width - 50),-targets[target]["Size"][1]]
                    #targets[target]["Idle"] = False
                #else:
                
                targets[target]["Location"][1] += targets[target]["Speed"]
                x, y = targets[target]["Location"]
                w, h = targets[target]["Size"]
                #erinevate objektide erinevad pildid, võimalus lihtsamini teha andes piltidele eraldi muutuja
                if targets[target]["Type"] == "health":
                    item(x, y, w, h,targets[target]["Color"],targets[target]["HCOLOR"],target,m=clickpos,image=sprite_jook)
                elif targets[target]["Type"] == "fine":
                    item(x, y, w, h,targets[target]["Color"],targets[target]["HCOLOR"],target,m=clickpos,image=sprite_trahv)
                elif targets[target]["Type"] == "lisa":
                    item(x, y, w, h,targets[target]["Color"],targets[target]["HCOLOR"],target,m=clickpos,image=sprite_lisa)
                elif targets[target]["Type"] == "kodutöö":
                    item(x, y, w, h,targets[target]["Color"],targets[target]["HCOLOR"],target,m=clickpos,image=sprite_kodu)
                elif targets[target]["Type"] == "kt":
                    item(x, y, w, h,targets[target]["Color"],targets[target]["HCOLOR"],target,m=clickpos,image=sprite_kt)
                elif targets[target]["Type"] == "eksam":
                    item(x, y, w, h,targets[target]["Color"],targets[target]["HCOLOR"],target,m=clickpos,image=sprite_eksam)
                elif targets[target]["Type"] == "projekt":
                    item(x, y, w, h,targets[target]["Color"],targets[target]["HCOLOR"],target,m=clickpos,image=sprite_projekt)
                else:
                    item(x, y, w, h,targets[target]["Color"],targets[target]["HCOLOR"],target,m=clickpos)
                if targets[target]["Location"][1] > height:
                    targets[target]["Location"] = [random.randint(25, width - 50),-50]
                    if targets[target]["Lifesaver"] == 0:
                        score -= targets[target]["Value"] * 2
                        if score < 0:
                            score = 0
                        lives -= 1
            
            #sihtmärkide lisamine peale mingi tulemuse saavutamist
            if milestone1 == False:
                if score > 25:
                    milestone1 = True
                    targets["m1"] = {"Value": 3, "Speed": 0.4, "Size": [100,60], "Location": [random.randint(25, screen.get_size()[0] - 50),-100], "Color": YELLOW, "HCOLOR": BLACK, "Lifesaver": 0, "Type": "kodutöö"}
            elif milestone2 == False:
                if score > 75:
                    milestone2 = True
                    #targets["h1"] = {"Value": 4, "Speed": 0.5, "Size": [74,30], "Location": [random.randint(25, screen.get_size()[0] - 50),-100], "Color": RED, "HCOLOR": BLACK, "Lifesaver": 0, "Type": "projekt"}
                    targets["h1"] = {"Value": 5, "Speed": 0.5, "Size": [76,76], "Location": [random.randint(25, screen.get_size()[0] - 50),-100], "Color": YELLOW, "HCOLOR": BLACK, "Lifesaver": 0, "Type": "kt"}
                    targets["ls"] = {"Value": 0, "Speed": 0.5, "Size": [32,92], "Location": [random.randint(25, screen.get_size()[0] - 50),-1000], "Color": BLUE, "HCOLOR": BLACK, "Lifesaver": 2, "Type": "health"}
            elif milestone3 == False:
                if score > 150:
                    milestone3 = True
                    targets["m2"] = {"Value": 4, "Speed": 0.4, "Size": [76,76], "Location": [random.randint(25, screen.get_size()[0] - 50),-100], "Color": YELLOW, "HCOLOR": BLACK, "Lifesaver": 0, "Type": "kt"}
                    targets["h3"] = {"Value": 6, "Speed": 0.6, "Size": [74,30], "Location": [random.randint(25, screen.get_size()[0] - 50),-100], "Color": RED, "HCOLOR": BLACK, "Lifesaver": 0, "Type": "projekt"}
            elif milestone4 == False:
                if score > 300:
                    milestone4 = True
                    targets["h2"] = {"Value": 8, "Speed": 1, "Size": [80,80], "Location": [random.randint(25, screen.get_size()[0] - 50),-100], "Color": RED, "HCOLOR": BLACK, "Lifesaver": 0, "Type": "eksam"}
                    targets["d1"] = {"Value": 0, "Speed": 0.7, "Size": [44,56], "Location": [random.randint(25, screen.get_size()[0] - 50),-100], "Color": DRED, "HCOLOR": BLACK, "Lifesaver": -1, "Type": "fine"}

        else:
            #kui mäng läbi saab
            best = salvesta_skoor(score)
            pygame.draw.rect(screen, GRAY, (width/2-130, height/2 -80, 260, 160))
            CreateText("Mäng läbi", "Verdana", 32, width/2,height/2-50 ,BLACK)
            CreateText("Skoor: " + str(score), "Verdana", 32, width/2,height/2 ,BLACK)
            CreateText("Rekord: " + str(best), "Verdana", 32, width/2,height/2+50 ,BLACK)
        #hiir
        mouse = pygame.mouse.get_pos()
        #nupud ja menüüelemendid
        button("Tagasi",25,height - 75,100,50,YELLOW2,WHITE,YELLOW,True,backtomenu,m=clickpos)
        CreateText("Skoor: " + str(score), "Verdana", 24, 60 + 6*len(str(score)),10 ,BLACK)
        CreateText("Elud: " + str(lives), "Verdana", 24, 60 + 6*len(str(lives)),30 ,BLACK)
        
        pygame.display.update()
#AimTraining()