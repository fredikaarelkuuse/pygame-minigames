# Mäng 2 – Pygame
# Autorid: Fredi Kaarel Kuuse, Mihkel Põldvere
import pygame
import sys
import os
import random

pygame.init()

helekollane = (255, 255, 224) #Defineerin RGB koodiga hetkel kasutatavad värvused
kollane = (255, 255, 0)
roheline = (0, 255, 0)
punane = (255, 0, 0)
sinine = (0, 0, 255)
must = (0, 0, 0)
hall = (192, 192, 192)
tumehall = (169, 169, 169)

#pilt
def resource_path(relative_path):
    if hasattr(sys, 'frozen'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(relative_path)

ekraan = pygame.display.set_mode((960, 540))
laius, pikkus = 960, 540
pildid = [pygame.image.load(resource_path('sprites/tiksumäng/takistus_test1.png')).convert_alpha(), 
          pygame.image.load(resource_path('sprites/tiksumäng/takistus_test2.png')).convert_alpha()]

pildid2 = [pygame.image.load(resource_path('sprites/tiksumäng/takistus_test3.png')).convert_alpha()]

pygame.display.set_caption("Mäng 2")

FPS = pygame.time.Clock() #Määran funktsiooni, mis tagab mängukiiruse ühtluse

#Teksti loomine (see on game1.py kood)
def CreateText(msg,font,fs,x,y,tc):
    Text = pygame.font.SysFont(font, fs)
    textSurf = Text.render(msg, True, tc)
    textRect = textSurf.get_rect()
    textRect.center = (x,y)
    ekraan.blit(textSurf, textRect)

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

    def __init__(self, t_laius, t_pikkus, x_algus, y_algus, pilt, x_skoor=None, muutuv = False):
        self.t_laius = t_laius #Kui lai on takistus
        self.t_pikkus = t_pikkus #Kui pikk on takistus

        self.x_algus = x_algus #Vasak äär
        self.y_algus = y_algus #Ülemine äär
        self.pilt = pilt #Sprite mis takistusele peale kuvatakse
        self.x_skoor = x_skoor #x-i väärtus, mille ületamisel saab mängija punkti

        self.muutuv = muutuv #Määrab, kas takistus võib muutuda keerulisemaks takistuseks

    def t_vasakule(self, kiirus=2): #2 on katsetuse käigus jäänud sobiv muut
        if self.x_algus + 2 * self.t_laius <= self.t_laius: #Kui takistus on ekraanilt maas
            if self.muutuv:
                self.__class__ = keeruline_takistus
                self.tõuseb = True
                self.max_tõus = random.randint(100, 150)
            else:
                self.x_algus = laius
                self.pilt = random.choice(pildid)
                self.x_skoor = laius + self.t_laius
                self.t_pikkus = random.uniform(pikkus*0.2, pikkus*0.8) #Ülemise osa pikkus valitakse suvaliselt
        else:
            self.x_algus -= kiirus
            self.x_skoor -= kiirus


    def t_vasakule_alumine(self, eelneva_lõpp, kiirus=2): 
        if self.x_algus + 2 * self.t_laius <= self.t_laius:
            if self.muutuv:
                self.__class__ = keeruline_takistus
            else:
                self.x_algus = laius
                self.pilt = random.choice(pildid)
                self.y_algus = eelneva_lõpp + 100 #Arvestame juurde ülemise takistuse lõpu, et tekiks värav
        else:
            self.x_algus -= kiirus


class keeruline_takistus(takistus): #Keeruline takistus tähendab seda, et see liigub ülesse ja alla

    def __init__(self, t_laius, t_pikkus, x_algus,  y_algus, pilt, x_skoor, tõuseb, max_tõus):
        super().__init__(t_laius, t_pikkus, x_algus,  y_algus, pilt, x_skoor)
        self.tõuseb = tõuseb #True/False, kas värav tõuseb
        self.max_tõus = max_tõus #Kui palju ta maksimaalselt liigub (esimest korda on lihtsam ja siis pisut suurem vahemaa)

    def v_liikumine(self, v_kiirus=1, piir=0): #Vertikaalne liikumine
        if self.tõuseb: #Kui takistus tõuseb siis ülemine piir liigub kõrgemale
            self.y_algus -= v_kiirus
        else: #Juhul kui takistus enam ei tõuse, liigu ülemine piir tagasi alla
            self.y_algus += v_kiirus
        
        if self.y_algus <= piir - self.max_tõus: #Kui nihe on piisavalt suur siis tõusmine lakkab
            self.tõuseb = False
        
        if self.y_algus >= piir: #Kui nihe on tagasi alguses, siis tõusmine algab
            self.tõuseb = True

    def t_vasakule(self, kiirus=2):
        if self.x_algus + 2 * self.t_laius <= self.t_laius:
            self.x_algus = laius
            self.pilt = random.choice(pildid2)
            self.max_tõus = random.randint(100, 150)

            self.x_skoor = laius + self.t_laius
            self.y_algus = 0 #Taastame stardipositsiooni
            self.t_pikkus = random.uniform(pikkus*0.30, pikkus*0.80)
        else:
            self.x_algus -= kiirus
            self.x_skoor -= kiirus
            self.v_liikumine()

    def t_vasakule_alumine(self, ülemise_lõpp, ülemise_suund, ülemise_max, kiirus=2): 
        if self.x_algus + 2 * self.t_laius <= self.t_laius:
            self.x_algus = laius
            self.pilt = random.choice(pildid2) 
            self.y_algus = ülemise_lõpp + 100 #Arvestame juurde ülemise takistuse lõpu, et tekiks värav
        else:
            self.tõuseb = ülemise_suund
            self.max_tõus = ülemise_max
            self.x_algus -= kiirus
            self.v_liikumine()

def kaotus(skoor): #Kutsutakse välja kui mängija kaotab (võtab sisendiks kogutud skoori)
        
        menüü = pygame.Surface((360, 240))
        menüü.set_alpha(230) #Salvestab läbipaistvuse väärtuse (pikslite värvid segatakse kokku)
        menüü.fill(tumehall)
        
        ekraan.blit(menüü, (300, 120))

        while True:
            hiire_pos = pygame.mouse.get_pos() #Salvestab hiire asukoha

            CreateText("Mäng läbi!", "Verdana", 48, 480, 160, must)
            CreateText("Skoor: " + str(skoor), "Verdana", 48, 480, 240, must)

            korrata_nupp = pygame.Rect(320, 280, 140, 60)
            välju_nupp = pygame.Rect(500, 280, 140, 60)

            pygame.draw.rect(ekraan, kollane if  korrata_nupp.collidepoint(hiire_pos) else sinine,  korrata_nupp)
            pygame.draw.rect(ekraan, kollane if  välju_nupp.collidepoint(hiire_pos) else punane,  välju_nupp)

            CreateText("Korrata", "Verdana", 24, 390, 310, must)
            CreateText("Välju", "Verdana", 24, 570, 310, must)

            for sündmus in pygame.event.get():
                if sündmus.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if sündmus.type == pygame.MOUSEBUTTONDOWN and sündmus.button == 1:
                    if korrata_nupp.collidepoint(hiire_pos):
                        tiksu() #Rekursioon (ärge käivitage mängu 500 korda järjest)
                        return #Igale rekursioonile järgneb return, et me korraga kõigest väljuks
                    if välju_nupp.collidepoint(hiire_pos):
                        ekraan.fill(helekollane)
                        return #Soov väljuda

                if sündmus.type == pygame.KEYDOWN: #Lisamugavuseks saab hiire asemel klahve vajutada
                    if sündmus.key == pygame.K_r:
                        tiksu()
                        return
                    if sündmus.key == pygame.K_q:
                        ekraan.fill(helekollane)
                        return
                    
            pygame.display.flip()
            FPS.tick(60) #60 kaadrit sekundis

def tiksu(): #Mängu põhfunktsioon algväärtustega

    #Takistused on paarikaupa (paaris (ka 0) on ülemised ja paaritud alumised)
    takistus0 = takistus(50, random.uniform(pikkus*0.2, pikkus*0.8), laius * 0.5, 0, random.choice(pildid), 50 + laius * 0.5) 
    takistus1 = takistus(50, pikkus, laius * 0.5, takistus0.t_pikkus + 100, random.choice(pildid))

    takistus2 = takistus(50, random.uniform(pikkus*0.2, pikkus*0.8), laius * 0.75, 0, random.choice(pildid), 50 + laius * 0.75) 
    takistus3 = takistus(50, pikkus, laius * 0.75, takistus2.t_pikkus + 100, random.choice(pildid))

    takistus4 = takistus(50, random.uniform(pikkus*0.2, pikkus*0.8), laius, 0, random.choice(pildid),50 + laius)
    takistus5 = takistus(50, pikkus, laius, takistus4.t_pikkus + 100, random.choice(pildid))

    takistus6 = takistus(50, random.uniform(pikkus*0.2, pikkus*0.8), laius * 1.25, 0, random.choice(pildid), 50 + laius * 1.25)
    takistus7 = takistus(50, pikkus, laius * 1.25, takistus6.t_pikkus + 100, random.choice(pildid))

    takistused = [takistus0, takistus1, takistus2, takistus3, takistus4, takistus5, takistus6, takistus7]
    loositakistused = [0, 2, 4, 6] #Järjend, mida kasutakse hiljem juhuslikkuse jaoks

    #Järjendis ohutsoonid kirjutatakse pidevalt üle alad, kus mängija olla ei tohi (kaotab)
    ohutsoonid =[None, None, None, None, None, None, None, None]

    mängija0 = mängija()

    skoor, raskusaste = 0, 0

    while True: #Põhitsükkel
        ekraan.fill(helekollane)

        if raskusaste == 10 and len(loositakistused) > 0: #Iga kord kui mängija teenib 10 punkti läheb 1 suvaline takisuts keerulisemaks
            loos = random.choice(loositakistused)

            takistused[loos].muutuv = True
            takistused[loos + 1].muutuv = True
            loositakistused.remove(loos) #Eemaldame loosivõitnu takistuse, et ei tekiks kordust
            raskusaste = 0 #Hakkame lugema uue taseme poole

        mängija0.mängija_liikumine() #Arvutused seoses mängija positsiooniga
        #Siin lisatakse mängija y koordinaadile tema nihe.
        mängija_pos = pygame.Rect(laius/5, pikkus/2 - mängija0.nihe, 20, 20) #Mängija ristküliku määramine.
        pygame.draw.rect(ekraan, roheline, mängija_pos)

        #Käib läbi iga takistuse
        for objekt in takistused:

            if takistused.index(objekt) % 2 == 0: #Paarisarvulised indeksid on seatud alati ülemiseks takistuseks
                objekt.t_vasakule()
                sprite_alguspunkt = (objekt.x_algus, objekt.t_pikkus - pikkus) #Arvutab vertikaalse muudu (kuhu tuleb pilt panna)
                lõpp = objekt.t_pikkus #Vahe tekitamiseks on vaja ülemise takistuse lõppu

                if objekt.x_skoor < mängija_pos[0]: #Kontrollime, kas mängija väärib punkti
                    objekt.x_skoor = laius #Tõstame skoori x-i ekraani lõppu, et seda mitte mitu korda arvestada
                    skoor += 1
                    raskusaste += 1

                if type(objekt) == keeruline_takistus: #Liikumise kooskõlastamiseks on vaja ülemise suunda ja juhuslikku maksimaalset tõusu
                    suund = objekt.tõuseb
                    max = objekt.max_tõus
                    sprite_alguspunkt = (objekt.x_algus, objekt.t_pikkus + objekt.y_algus - pikkus)

            else: #Tegu on alumise takistusega ja kutsume nende funktsioonid välja lisainfoga ülemistelt

                if type(objekt) == keeruline_takistus:
                    objekt.t_vasakule_alumine(lõpp, suund, max)
                else:
                    objekt.t_vasakule_alumine(lõpp)

                sprite_alguspunkt = (objekt.x_algus, objekt.y_algus) #Arvutan vertikaalse muudu


            ekraan.blit(objekt.pilt, sprite_alguspunkt)

            ristkülik = (objekt.x_algus, objekt.y_algus, objekt.t_laius, objekt.t_pikkus)

            ohutsoonid[takistused.index(objekt)] = (pygame.Rect(ristkülik))

        CreateText("Skoor: " + str(skoor), "Verdana", 24, 60 + 6*len(str(skoor)), 10, hall) #Skoor kirjutatakse kõige peale (paremale nurka)

        #Järjendist võetakse kõik ohutsoonid ja kontrollitakse, kas mängija neid puudutab
        for oht in ohutsoonid:
            if mängija_pos.colliderect(oht):
                pygame.draw.rect(ekraan, punane, oht)
                pygame.draw.rect(ekraan, roheline, mängija_pos)
                pygame.display.flip()
                kaotus(skoor)

                pygame.time.wait(10)
                pygame.event.clear() #Muidu võib väljumiseks tehtud vajutus uuesti mängu viia
                return #Väljuma tiksu mängust

        if mängija_pos[1] < 0 or mängija_pos[1] > pikkus - 20: #Kui mängija on ekraanilt väljas, siis ta kaotab
            pygame.draw.rect(ekraan, punane, mängija_pos)
            pygame.display.flip()
            kaotus(skoor)

            pygame.time.wait(10)
            pygame.event.clear() #Muidu võib väljumiseks tehtud vajutus uuesti mängu viia
            return #Väljuma tiksu mängust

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

            if sündmus.type == pygame.MOUSEBUTTONDOWN and sündmus.button == 1:
                mängija0.energia = 3 #Klahvivajutus annab kohe energiat, et lubada kiiremaid manöövreid
                mängija0.nihe += mängija0.energia
                mängija0.kukkumine = False #Mängija enam ei kuku
                    
        pygame.display.flip() #Värskendab ekraani
        FPS.tick(60) #60 kaadrit sekundis

#tiksu()