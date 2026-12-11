# Mäng 2 – Pygame
# Autorid: Fredi Kaarel Kuuse, Mihkel Põldvere
import pygame
import sys
import random

pygame.init()

helekollane = (255, 255, 224) #Defineerin RGB koodiga hetkel kasutatavad värvused
roheline = (0, 255, 0)
punane = (255, 0, 0)
sinine = (0, 0, 255)


ekraan = pygame.display.set_mode((960, 540)) #Objektide suurus vastavalt ekraani suurusele pole veel lisatud, aga on plaanis
laius, pikkus = ekraan.get_size()
pygame.display.set_caption("Mäng 2")

FPS = pygame.time.Clock() #Määran funktsiooni, mis tagab mängukiiruse ühtluse

#Mängija liikumise sõnastik, kus olemas võtmed ja baasväärtused
mängija_liikumine = {'kukkumine': True, 'nihe': 0, 'kiirendus': 0, 'energia': 3}

class mängija:

    def __init__(self, kukkumine=True, nihe=0, kiirendus=0, energia=3):
        self.kukkumine = kukkumine #True/False, kas mängija kukub
        self.nihe = nihe #Mängija asukoht võrreldes stardipositsiooniga
        self.kiirendus = kiirendus
        self.energia = energia

    def mängija_liikumine(self):
        if self.kukkumine:
            self.kiirendus += 0.1
            self.nihe -= self.kiirendus
        else:
            self.nihe += self.energia
            self.energia -= 0.1 #Energia kahaneb ehk hoog on algul kiirem
            if self.energia <= 0:
                self.kukkumine = True
                self.kiirendus = 0

class takistus:

    def __init__(self, t_laius, t_pikkus, x_algus=laius, y_algus=0):
        self.t_laius = t_laius #Kui lai on takistus
        self.t_pikkus = t_pikkus #Kui pikk on takistus
        self.x_algus = x_algus #Vasak äär
        self.y_algus = y_algus #Ülemine äär

    def t_vasakule(self, kiirus=2): #-2 on katsetuse käigus sobiv muut
        if self.x_algus + 2 * self.t_laius <= self.t_laius:
            self.x_algus = laius
            self.t_pikkus = random.uniform(pikkus*0.2, pikkus*0.8) #Värava jaoks ruumi
        else:
            self.x_algus -= kiirus

class alumine_takistus(takistus):

    def t_vasakule(self, eelneva_lõpp, kiirus=2): 
            if self.x_algus + 2 * self.t_laius <= self.t_laius:
                self.x_algus = laius 
                self.y_algus = eelneva_lõpp + 100 #Arvestame juurde ülemise takistuse lõpu, et tekiks värav
            else:
                self.x_algus -= kiirus

#Takistused on paarikaupa (paaris (ka 0) on ülemised ja paaritud alumised)
takistus0 = takistus(50, random.uniform(pikkus*0.2, pikkus*0.8), laius * 0.5) 
takistus1 = alumine_takistus(50, pikkus, laius * 0.5, takistus0.t_pikkus + 100)

takistus2 = takistus(50, random.uniform(pikkus*0.2, pikkus*0.8), laius * 0.75) 
takistus3 = alumine_takistus(50, pikkus, laius * 0.75, takistus2.t_pikkus + 100)

takistus4 = takistus(50, random.uniform(pikkus*0.2, pikkus*0.8), laius) 
takistus5 = alumine_takistus(50, pikkus, laius, takistus4.t_pikkus + 100)

takistus6 = takistus(50, random.uniform(pikkus*0.2, pikkus*0.8), laius * 1.25) 
takistus7 = alumine_takistus(50, pikkus, laius * 1.25, takistus6.t_pikkus + 100)

takistused = [takistus0, takistus1, takistus2, takistus3, takistus4, takistus5, takistus6, takistus7]
#Järjendis ohutsoonid kirjutatakse pidevalt üle alad, kus mängija olla ei tohi
ohutsoonid =[None, None, None, None, None, None, None, None]

mängija0 = mängija()
        
def kaotus(): #Kutsutakse välja kui mängija kaotab ja "jäätab" ekraani. Hiljem peaks olema võimalik näha skoori ja uuesti alustada
    while True:
        for sündmus in pygame.event.get():
            if sündmus.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        FPS.tick(60) #60 kaadrit sekundis

while True: #Põhitsükkel
    ekraan.fill(helekollane)

    #Käib läbi iga takistuse
    for objekt in takistused:
        if takistused.index(objekt) % 2 == 0: #Paaris indeksid on alati ülemised takistused
            objekt.t_vasakule()
            lõpp = objekt.t_pikkus #Vahe tekitamiseks on vaja ülemise takistuse lõppu
        else:
            objekt.t_vasakule(lõpp) #Paaritu indeksi korral kasutab ülemise takistuse lõppu

        ristkülik = (objekt.x_algus, objekt.y_algus, objekt.t_laius, objekt.t_pikkus)
        pygame.draw.rect(ekraan, sinine, ristkülik)

        ohutsoonid[takistused.index(objekt)] = (pygame.Rect(ristkülik))

    mängija0.mängija_liikumine() #Arvutused seoses mängija positsiooniga
    #Siin lisatakse mängija y koordinaadile tema nihe.
    mängija_pos = pygame.Rect(laius/5, pikkus/2 - mängija0.nihe, 20, 20) #Mängija ristküliku määramine.
    pygame.draw.rect(ekraan, roheline, mängija_pos)

    #Paari kaupa (oht ja turvaline) kontrollitakse, kas mängija on nendega ühenduses
    for oht in ohutsoonid:
        if mängija_pos.colliderect(oht):
            pygame.draw.rect(ekraan, punane, oht)
            pygame.draw.rect(ekraan, roheline, mängija_pos)
            pygame.display.flip()
            kaotus()

    if mängija_pos[1] < 0 or mängija_pos[1] > pikkus - 20: #Kui mängija on ekraanilt väljas, siis ta kaotab
        pygame.draw.rect(ekraan, punane, mängija_pos)
        pygame.display.flip()
        kaotus()

    #Sündmuste kontroll
    for sündmus in pygame.event.get():
        if sündmus.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
            
        if sündmus.type == pygame.KEYDOWN:
            if sündmus.key == pygame.K_SPACE: 
                mängija0.energia = 3 #Klahvivajutus annab kohe energiat, et lubada kiiremaid manöövreid
                mängija0.nihe += mängija0.energia
                mängija0.kukkumine = False #Mängija enam ei kuku
                
    pygame.display.flip() #Värskendab ekraani
    FPS.tick(60) #60 kaadrit sekundis