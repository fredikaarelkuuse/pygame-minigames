# Mäng 2 – Pygame
# Autorid: Fredi Kaarel Kuuse, Mihkel Põldvere
import pygame
import sys
import os
import random

pygame.init()

# Defineerin RGB koodiga hetkel kasutatavad värvused
helekollane = (255, 255, 224) 
kollane = (255, 255, 0)
punane = (255, 0, 0)
sinine = (0, 0, 255)
must = (0, 0, 0)
tumehall = (169, 169, 169)

# Piltide otsimine õigest kaustast
def resource_path(relative_path):
    if hasattr(sys, 'frozen'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(relative_path)

tavalise_pildid = [pygame.image.load(resource_path('sprites/tiksumäng/takistus1.png')).convert_alpha(), 
          pygame.image.load(resource_path('sprites/tiksumäng/takistus2.png')).convert_alpha(),
          pygame.image.load(resource_path('sprites/tiksumäng/takistus3.png')).convert_alpha(),
          pygame.image.load(resource_path('sprites/tiksumäng/takistus4.png')).convert_alpha()]

aeglase_pildid = [pygame.image.load(resource_path('sprites/tiksumäng/aeglane_takistus1.png')).convert_alpha(),
                 pygame.image.load(resource_path('sprites/tiksumäng/aeglane_takistus2.png')).convert_alpha()]

kiire_pildid = [pygame.image.load(resource_path('sprites/tiksumäng/kiire_takistus1.png')).convert_alpha(),
                   pygame.image.load(resource_path('sprites/tiksumäng/kiire_takistus2.png')).convert_alpha()]

mängija_pilt = pygame.image.load(resource_path('sprites/tiksumäng/tiksu.png')).convert_alpha()

pygame.display.set_caption("Tiksu Flappy")

ekraan = pygame.display.set_mode((960, 540)) # Ekraani suurus
laius, pikkus = 960, 540

FPS = pygame.time.Clock() # Määran funktsiooni, mis tagab mängukiiruse ühtluse

class mängija: # Klass mängija jaoks

    def __init__(self, kukkumine=True, nihe=0, kiirendus=0, energia=3):
        self.kukkumine = kukkumine # True/False, kas mängija kukub
        self.nihe = nihe # Mängija asukoht võrreldes stardipositsiooniga
        self.kiirendus = kiirendus # Raskuskiirendus
        self.energia = energia # Hüppehetke energia ehk ülesse poole liikumine

    def mängija_liikumine(self): 
        if self.kukkumine:
            self.kiirendus += 0.1 # Mängija kukub järjest kiiremini
            self.nihe -= self.kiirendus
        else:
            self.nihe += self.energia # Hüppe korral liigub mängjia energia kulul ülesse
            self.energia -= 0.1 # Energia kahaneb ehk hoog on algul kiirem
            if self.energia <= 0:
                self.kukkumine = True 
                self.kiirendus = 0

class takistus: # Klass takistuse jaoks

    def __init__(self, t_laius, t_pikkus, x_algus, y_algus, pilt, x_skoor=None, muutuv = False):
        self.t_laius = t_laius # Kui lai on takistus
        self.t_pikkus = t_pikkus # Kui pikk on takistus

        self.x_algus = x_algus # Vasak äär
        self.y_algus = y_algus # Ülemine äär

        self.pilt = pilt # Sprite mis takistusele peale kuvatakse

        self.x_skoor = x_skoor # x-i väärtus, mille ületamisel saab mängija punkti

        self.muutuv = muutuv # Määrab, kas takistus võib muutuda keerulisemaks takistuseks

    def t_vasakule(self, kiirus=2): # Liigutab takistust vasakule
        if self.x_algus + 2 * self.t_laius <= self.t_laius: #Kui takistus on ekraanilt maas

            if self.muutuv: # Kui takistus on määratud muutuma
                self.__class__ = keeruline_takistus

                # Määrab uued algväärtused, mis muidu puudu oleks
                self.tõuseb = True 
                self.max_tõus = random.randint(75, 150)
                self.v_kiirus = 0.5

            else:
                self.x_algus = laius # Takistus liigub uuesti ekraani äärde (teeb ringe)
                self.pilt = random.choice(tavalise_pildid)
                self.x_skoor = laius + self.t_laius # Skoor on vahetult pärast takistust
                self.t_pikkus = random.uniform(pikkus*0.2, pikkus*0.8) #Ülemise osa pikkus valitakse suvaliselt

        else: # Liigutame takistusi
            self.x_algus -= kiirus
            self.x_skoor -= kiirus


    def t_vasakule_alumine(self, eelneva_lõpp, kiirus=2): # Liigutab alumist takistust vasakule
        if self.x_algus + 2 * self.t_laius <= self.t_laius:

            if self.muutuv:
                self.__class__ = keeruline_takistus

            else:
                self.x_algus = laius
                self.pilt = random.choice(tavalise_pildid)
                self.y_algus = eelneva_lõpp + 100 # Arvestame juurde ülemise takistuse lõpu, et tekiks värav
    
        else:
            self.x_algus -= kiirus


class keeruline_takistus(takistus): # Keeruline takistus tähendab seda, et see liigub ülesse ja alla

    def __init__(self, t_laius, t_pikkus, x_algus,  y_algus, pilt, x_skoor, tõuseb, max_tõus, v_kiirus):
        super().__init__(t_laius, t_pikkus, x_algus,  y_algus, pilt, x_skoor)

        self.tõuseb = tõuseb # True/False, kas värav tõuseb
        self.max_tõus = max_tõus # Kui palju ta maksimaalselt liigub 
        self.v_kiirus = v_kiirus # Vertikaalne kiirus

    def v_liikumine(self, piir=0): # Vertikaalne liikumine
        if self.tõuseb: # Kui takistus tõuseb siis ülemine piir liigub kõrgemale
            self.y_algus -= self.v_kiirus
        else: # Juhul kui takistus enam ei tõuse, liigu ülemine piir tagasi alla
            self.y_algus += self.v_kiirus
        
        if self.y_algus <= piir - self.max_tõus: # Kui nihe on piisavalt suur siis tõusmine lakkab
            self.tõuseb = False
        
        if self.y_algus >= piir: # Kui nihe on tagasi alguses, siis tõusmine algab uuesti
            self.tõuseb = True

    def t_vasakule(self, kiirused, kiirus=2):
        if self.x_algus + 2 * self.t_laius <= self.t_laius:
            self.x_algus = laius
            self.x_skoor = laius + self.t_laius

            self.y_algus = 0 # Taastame stardipositsiooni
            self.t_pikkus = random.uniform(pikkus*0.3, pikkus*0.8) # Võtame ülemisele takistusele uue pikkuse

            self.max_tõus = random.randint(75, 150) # Valib uue liikumisvahemiku
            self.v_kiirus = random.choice(kiirused) # Valib takistusele uue vertikaalse kiiruse

            if self.v_kiirus == 0.5:
                self.pilt = random.choice(aeglase_pildid) # Valib aeglasele takistusele uue pildi
            else:
                self.pilt = random.choice(kiire_pildid) # Valib kiirele takistusele uue pildi

        else:
            self.x_algus -= kiirus
            self.x_skoor -= kiirus
            self.v_liikumine() # Lisaks horisontaalselt on vaja liikuda vertikaalselt

    def t_vasakule_alumine(self, ülemise_lõpp, ülemise_suund, ülemise_max, ülemise_v_kiirus, kiirus=2): 
        if self.x_algus + 2 * self.t_laius <= self.t_laius:
            self.x_algus = laius
            self.y_algus = ülemise_lõpp + 100

            self.v_kiirus = ülemise_v_kiirus # Ülemine takistus annab kiiruse, pildid peavad ka klappima
            if self.v_kiirus == 0.5:
                self.pilt = random.choice(aeglase_pildid)
            else:
                self.pilt = random.choice(kiire_pildid)

        else:
            self.tõuseb = ülemise_suund # Kas ülemine tõuseb
            self.max_tõus = ülemise_max # Millal ülemine liikumise lõpetab
            self.v_kiirus = ülemise_v_kiirus # Kui kiiresti ülemine liigub
            self.x_algus -= kiirus
            self.v_liikumine()

# Teksti loomine
def CreateText(msg,font,fs,x,y,tc):
    Text = pygame.font.SysFont(font, fs)
    textSurf = Text.render(msg, True, tc)
    textRect = textSurf.get_rect()
    textRect.center = (x,y)
    ekraan.blit(textSurf, textRect)

def kaotus(skoor): # Kutsutakse välja kui mängija kaotab (võtab sisendiks kogutud skoori)

        menüü = pygame.Surface((360, 240))
        menüü.set_alpha(230) # Salvestab läbipaistvuse väärtuse (pikslite värvid segatakse kokku)
        menüü.fill(tumehall)
        
        ekraan.blit(menüü, (300, 120))

        fail = "rekordid.txt" # Rekordite fail

        if os.path.isfile(fail): # Kui see eksisteerib
            with open(fail) as loe:
                sisu = loe.readlines()
                rekord = int(sisu[1].strip())

            if skoor > rekord: # Kui tegemist on uue rekordiga, siis kirjutame selle üle (selle mängu rekord on alati teisel real)
                rekord = skoor

                sisu[1] = str(skoor)
                with open(fail, "w") as kirjuta:
                    kirjuta.writelines(sisu) # Sisu teine rida on nüüd praegune skoor

        else: # Loome uue faili
            rekord = skoor
            with open(fail, "w") as loo:
                loo.write("0\n") # Faili pole olemas ehk esimesel mängul pole rekordit
                loo.write(str(skoor)) 


        while True:
            hiire_pos = pygame.mouse.get_pos() # Salvestab ja värskendab hiire asukoha

            CreateText("Mäng läbi!", "Verdana", 30, 480, 155, must)
            CreateText("Skoor: " + str(skoor), "Verdana", 30, 480, 200, must)
            CreateText("Rekord: " + str(rekord), "Verdana", 30, 480, 238, must)

            korrata_nupp = pygame.Rect(320, 280, 140, 60)
            välju_nupp = pygame.Rect(500, 280, 140, 60)

            pygame.draw.rect(ekraan, kollane if  korrata_nupp.collidepoint(hiire_pos) else sinine,  korrata_nupp)
            pygame.draw.rect(ekraan, kollane if  välju_nupp.collidepoint(hiire_pos) else punane,  välju_nupp)

            CreateText("Korrata (r)", "Verdana", 24, 390, 310, must)
            CreateText("Välju (q)", "Verdana", 24, 570, 310, must)

            for sündmus in pygame.event.get():
                if sündmus.type == pygame.QUIT: # Mängu saab ristist sulgeda
                    pygame.quit()
                    sys.exit()

                if sündmus.type == pygame.MOUSEBUTTONDOWN and sündmus.button == 1: # Kas vajutati alla vasak hiirenupp
                    if korrata_nupp.collidepoint(hiire_pos):
                        tiksu() # Rekursioon (mängu saab umbes 500 järjest uuesti alustada)
                        return # Igale tiksu väljakutsele järgneb return, et me korraga kõigest väljuks
                    if välju_nupp.collidepoint(hiire_pos):
                        ekraan.fill(helekollane)
                        return #Soov väljuda

                if sündmus.type == pygame.KEYDOWN: # Lisamugavuseks saab hiire asemel klahve vajutada
                    if sündmus.key == pygame.K_r:
                        tiksu()
                        return
                    if sündmus.key == pygame.K_q:
                        ekraan.fill(helekollane)
                        return
                    
            pygame.display.flip()
            FPS.tick(60) #60 kaadrit sekundis

def tiksu(): # Mängu põhfunktsioon algväärtustega

    # Takistused on paarikaupa (paaris (ka 0) on ülemised ja paaritud alumised)
    takistus0 = takistus(50, random.uniform(pikkus*0.2, pikkus*0.8), laius * 0.5, 0, random.choice(tavalise_pildid), 50 + laius * 0.5) 
    takistus1 = takistus(50, pikkus, laius * 0.5, takistus0.t_pikkus + 100, random.choice(tavalise_pildid))

    takistus2 = takistus(50, random.uniform(pikkus*0.2, pikkus*0.8), laius * 0.75, 0, random.choice(tavalise_pildid), 50 + laius * 0.75) 
    takistus3 = takistus(50, pikkus, laius * 0.75, takistus2.t_pikkus + 100, random.choice(tavalise_pildid))

    takistus4 = takistus(50, random.uniform(pikkus*0.2, pikkus*0.8), laius, 0, random.choice(tavalise_pildid),50 + laius)
    takistus5 = takistus(50, pikkus, laius, takistus4.t_pikkus + 100, random.choice(tavalise_pildid))

    takistus6 = takistus(50, random.uniform(pikkus*0.2, pikkus*0.8), laius * 1.25, 0, random.choice(tavalise_pildid), 50 + laius * 1.25)
    takistus7 = takistus(50, pikkus, laius * 1.25, takistus6.t_pikkus + 100, random.choice(tavalise_pildid))

    takistused = [takistus0, takistus1, takistus2, takistus3, takistus4, takistus5, takistus6, takistus7]
    loositakistused = [0, 2, 4, 6] # Järjend, mida kasutakse hiljem raskuse eskaleerumiseks
    ohutsoonid =[None, None, None, None, None, None, None, None]  # Järjend ohutsoonid kirjutatakse pidevalt üle. Need on alad, kus mängija kaotab

    mängija0 = mängija() # Loome objekti mängija, mille klass on mängija koos klassi algväärtustega

    skoor, eskalatsioon, eskalatsioonitase = 0, 0, 10 # Skoor ja eskalatsioon on alguses 0. Samuti määrame, et mäng eskaleerub kui eskalatsioonitase on 10
    kiiruse_tasemed = [0.5] # Seab paika vertikaalselt liikuvate takistuse võimalikud kiirused. Esialgu alati 0.5

    while True: # Põhitsükkel
        ekraan.fill(helekollane) # Taust

        if eskalatsioon == eskalatsioonitase and len(loositakistused) > 0: # Iga kord kui mängija teenib eskalatsioonitaseme jagu (10) punkte läheb 1 suvaline takisuts keerulisemaks
            loos = random.choice(loositakistused) # Valime suvalise takistuse

            takistused[loos].muutuv = True # Nii ülemine kui ka alumine saavad lipu muutuv
            takistused[loos + 1].muutuv = True 
            loositakistused.remove(loos) # Eemaldame loosivõitnu takistuse, et ei tekiks kordust
            if len(loositakistused) == 2:
                kiiruse_tasemed.append(1) # Kui pooled takistused liiguvad  vertikaalselt lisame suurema kiiruse järjendisse
            eskalatsioon = 0 # Hakkame lugema uue taseme poole

        mängija0.mängija_liikumine() # Arvutused seoses mängija positsiooniga

        mängija_pos = pygame.Rect(laius/5, pikkus/2 - mängija0.nihe, 20, 20) #Mängija ristküliku määramine.
        ekraan.blit(mängija_pilt, (mängija_pos[0], mängija_pos[1]))

        #Käib läbi iga takistuse
        for objekt in takistused:

            if takistused.index(objekt) % 2 == 0: #Paarisarvulised indeksid on seatud alati ülemiseks takistuseks

                if type(objekt) == takistus: # Tavaline takistus
                    objekt.t_vasakule()

                    lõpp = objekt.t_pikkus # Vahe tekitamiseks on alumisel vaja ülemise takistuse lõppu
                    sprite_alguspunkt = (objekt.x_algus, objekt.t_pikkus - pikkus) # Kuhu panna pilt

                else: 
                    objekt.t_vasakule(kiiruse_tasemed)
                    # Liikumise kooskõlastamiseks on vaja ülemise, lõppu, suunda, juhuslikku maksimaalset tõusu ja vertikaalset kiirust
                    lõpp = objekt.t_pikkus
                    suund = objekt.tõuseb
                    max = objekt.max_tõus
                    v_kiirus = objekt.v_kiirus

                    sprite_alguspunkt = (objekt.x_algus, objekt.t_pikkus + objekt.y_algus - pikkus)

                if objekt.x_skoor < mängija_pos[0]: # Kontrollime, kas mängija väärib punkti
                    objekt.x_skoor = laius # Tõstame skoori x-i ekraani lõppu, et seda mitte mitu korda arvestada
                    skoor += 1
                    eskalatsioon += 1
                    
            else: # Tegu on alumise takistusega ja kutsume nende funktsioonid välja lisainfoga ülemistelt

                if type(objekt) == keeruline_takistus:
                    objekt.t_vasakule_alumine(lõpp, suund, max, v_kiirus)
                else:
                    objekt.t_vasakule_alumine(lõpp)

                sprite_alguspunkt = (objekt.x_algus, objekt.y_algus)


            ekraan.blit(objekt.pilt, sprite_alguspunkt) # Joonistame pildi / sprite

            ristkülik = (objekt.x_algus, objekt.y_algus, objekt.t_laius, objekt.t_pikkus) # Defineerib ohutsooni ristküliku

            ohutsoonid[takistused.index(objekt)] = (pygame.Rect(ristkülik)) # Muudame kindlal indeksil ohutsooni väärtusi

        CreateText("Skoor: " + str(skoor), "Verdana", 24, 60 + 6*len(str(skoor)), 10, must) # Skoor kirjutatakse kõige peale (paremale nurka)

        # Järjendist võetakse kõik ohutsoonid ja kontrollitakse, kas mängija neid puudutab
        for oht in ohutsoonid:
            if mängija_pos.colliderect(oht): # Kui mängija ruut puudutab ohutsooni ristkülikult
                pygame.draw.rect(ekraan, punane, oht)
                ekraan.blit(mängija_pilt, (mängija_pos[0], mängija_pos[1]))
                pygame.display.flip()
                kaotus(skoor) # Kutsume välja koatuse

                pygame.time.wait(10)
                pygame.event.clear() # Muidu võib väljumiseks tehtud vajutus uuesti mängu viia
                return # Väljuma tiksu mängust

        if mängija_pos[1] < 0 or mängija_pos[1] > pikkus - 20: # Kui mängija on ekraanilt väljas, siis ta kaotab
            pygame.draw.rect(ekraan, punane, mängija_pos)
            pygame.display.flip()
            kaotus(skoor)

            pygame.time.wait(10)
            pygame.event.clear()
            return

        # Sündmuste kontroll
        for sündmus in pygame.event.get():
            if sündmus.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
                
            if sündmus.type == pygame.KEYDOWN: # Klahv on hüpe
                if sündmus.key == pygame.K_SPACE: 
                    mängija0.energia = 3 # Klahvivajutus annab kohe energiat, et lubada kiiremaid manöövreid
                    mängija0.nihe += mängija0.energia
                    mängija0.kukkumine = False #Mängija enam ei kuku

            if sündmus.type == pygame.MOUSEBUTTONDOWN and sündmus.button == 1: # Vasakut hiireklõpsu saab samuti vajutada
                mängija0.energia = 3
                mängija0.nihe += mängija0.energia
                mängija0.kukkumine = False

        pygame.display.flip() # Värskendab ekraani
        FPS.tick(60) # 60 kaadrit sekundis

#tiksu()