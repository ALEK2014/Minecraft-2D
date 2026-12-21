import pygame
from settings import SZEROKOSC_EKRANU, WYSOKOSC_EKRANU, ROZMIAR_BLOKU, POZIOM_TERENU, PRENDKOSC, GRAWITACJA, SILA_SKOKU, SZEROKOSC_SWIATA, MAX_PRENDKOSC_SPADANIA, ZASIEG

class Gracz:
    def __init__(self):
        self.szerokosc = 32
        self.wysokosc = 60
        self.x = SZEROKOSC_SWIATA * ROZMIAR_BLOKU // 2
        self.y = (POZIOM_TERENU - 2) * ROZMIAR_BLOKU - self.wysokosc
        self.prendkosc_y = 0
        self.na_ziemi_ksienzyca = False

    def ruch(self, swiat):
        klawisze = pygame.key.get_pressed()
        if klawisze[pygame.K_LEFT]:
            self.x -= PRENDKOSC
        if klawisze[pygame.K_RIGHT]:
            self.x += PRENDKOSC
        
        self.x = max(0, min(self.x, len(swiat[0])*ROZMIAR_BLOKU - self.szerokosc))
        for wysokosc in [self.y +2, self.y + self.wysokosc // 2]:
            cy = max(0, min(int(wysokosc) // ROZMIAR_BLOKU, len(swiat) -1))
            cx_lewy = max(0, min(int(self.x) // ROZMIAR_BLOKU, len(swiat[0]) -1))
            cx_prawy = max(0, min(int(self.x +self.szerokosc -1) // ROZMIAR_BLOKU, len(swiat[0]) -1))
            if swiat[cy][cx_lewy] != "powietrze":
                self.x = (cx_lewy + 1) * ROZMIAR_BLOKU
            elif swiat[cy][cx_prawy] != "powietrze":
                self.x = (cx_prawy) * ROZMIAR_BLOKU - self.szerokosc

        if self.na_ziemi_ksienzyca:

            cy_stupki = max(0, min(int(self.y + self.wysokosc - 2) // ROZMIAR_BLOKU, len(swiat) - 1))
            cx_lewy = max(0, min(int(self.x) // ROZMIAR_BLOKU, len(swiat[0]) -1))
            cx_prawy = max(0, min(int(self.x +self.szerokosc -1) // ROZMIAR_BLOKU, len(swiat[0]) -1))
            if swiat[cy_stupki][cx_lewy] != "powietrze" or swiat[cy_stupki][cx_prawy] != "powietrze":
                self.y -= ROZMIAR_BLOKU
        if klawisze[pygame.K_SPACE]:
            if self.na_ziemi_ksienzyca == True:
                self.prendkosc_y = SILA_SKOKU

#grawitacja mario
        self.prendkosc_y = min(self.prendkosc_y + GRAWITACJA, MAX_PRENDKOSC_SPADANIA)
        self.y += int(self.prendkosc_y)
        
        if self.prendkosc_y < 0:
            glowa_y = max(0, min(int(self.y) // ROZMIAR_BLOKU, len(swiat) - 1))
            cx_lewy = max(0, min(int(self.x) // ROZMIAR_BLOKU, len(swiat[0]) -1))
            cx_prawy = max(0, min(int(self.x + self.szerokosc -1) // ROZMIAR_BLOKU, len(swiat[0]) -1))
            if swiat[glowa_y][cx_lewy] != "powietrze" or swiat[glowa_y][cx_prawy] != "powietrze":
                self.prendkosc_y = 0
                self.y = (glowa_y + 1) * ROZMIAR_BLOKU
#kolizja z ziemią mario 
        dotykanie_y = (self.y + self.wysokosc) // ROZMIAR_BLOKU
        dotykanie_x_lewa = max(0, min(int(self.x) // ROZMIAR_BLOKU, len(swiat[0]) -1))
        dotykanie_x_prawa = max(0, min(int(self.x + self.szerokosc - 1) // ROZMIAR_BLOKU, len(swiat[0]) -1))

        if dotykanie_y < len(swiat):
            blok_lewy = swiat[dotykanie_y][dotykanie_x_lewa]
            blok_prawy = swiat[dotykanie_y][dotykanie_x_prawa]
            if blok_lewy != "powietrze" or blok_prawy != "powietrze":
                self.na_ziemi_ksienzyca = True
                self.prendkosc_y = 0
                self.y = dotykanie_y * ROZMIAR_BLOKU - self.wysokosc
            else:
                self.na_ziemi_ksienzyca = False
        else:
            self.na_ziemi_ksienzyca = False
    
    def jestem(self, screen, monimeraX, MonimeraY):
        x = self.x - monimeraX
        y = self.y - MonimeraY
        pygame.draw.rect(screen, (0, 196, 224), (x + 5, y + 12, self.szerokosc - 15, self.wysokosc - 18))
        pygame.draw.rect(screen, (0, 0, 156), (x + 5, y + 40, self.szerokosc - 15, self.wysokosc //2 - 10))
        pygame.draw.rect(screen, (0, 196, 224), (x - 3, y + 12, self.szerokosc - 24 , self.wysokosc - 36))
        pygame.draw.rect(screen, (0, 196, 224), (x + 22, y + 12, self.szerokosc - 24 , self.wysokosc - 36))
        pygame.draw.rect(screen, (245, 224, 209), (x + 5, y - 3, self.szerokosc - 15, self.wysokosc - 45))


    def andrzeju_za_daleko_tu_bloku_nie_postawisz(self, swiat, my, mx):
        srodek_gracza_x = self.x + self.szerokosc / 2 
        srodek_gracza_y = self.y + self.wysokosc / 4
        srodek_bloku_x = mx * ROZMIAR_BLOKU + ROZMIAR_BLOKU / 2
        srodek_bloku_y = my * ROZMIAR_BLOKU + ROZMIAR_BLOKU / 2
        dx = srodek_bloku_x - srodek_gracza_x
        dy = srodek_bloku_y - srodek_gracza_y
        odleglosc = (dx * dx + dy * dy) ** 0.5



        return odleglosc > ZASIEG * ROZMIAR_BLOKU

