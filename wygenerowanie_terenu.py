from settings import SZEROKOSC_SWIATA, WYSOKOSC_SWIATA, POZIOM_TERENU, WYSOKOSC_SWIATA
import random
def stworzenie_pustego_swiata():
    swiat = [] 
    #SZEROKOSC_SWIATA = SZEROKOSC_EKRANU // ROZMIAR_BLOKU
    #WYSOKOSC_SWIATA = WYSOKOSC_SWIATA // ROZMIAR_BLOKU
    for y in range(WYSOKOSC_SWIATA):
        wiersz = []
        for x in range(SZEROKOSC_SWIATA):
            wiersz.append("powietrze")
        swiat.append(wiersz)

    return swiat


def generator_terenu_A(swiat):

    KROK = 4

    liczba_losowan = SZEROKOSC_SWIATA // KROK + 2

    punkty = [POZIOM_TERENU + random.randint(-2, 2) for losowanie in range(liczba_losowan)]
#interpolacja
    for x in range(SZEROKOSC_SWIATA):
        segment = x // KROK
        essa = (x % KROK) / KROK
        essa_plynne = essa*essa*(3 - 2*essa)
        p1 = punkty[segment]
        p2 = punkty[segment + 1]
        wysokosc = round(p1 + essa_plynne*(p2 - p1))

        for y in range(WYSOKOSC_SWIATA):
            if y < wysokosc:
                swiat[y][x] = "powietrze"
            elif y == wysokosc:
                swiat[y][x] = "trawa"
            elif y <= wysokosc +3:
                swiat[y][x] = "ziemia"
            else:
                swiat[y][x] = "kamien"
            
    return swiat

def nudne_generowanie_drzewa(swiat, x, y):
    for pien in range(1, 4):
        ny_blokow = y - pien
        if 0 <= ny_blokow < WYSOKOSC_SWIATA:
            swiat[ny_blokow][x] = "drewno"
    for dy, szerokosc in [(-5, 1), (-4, 2), (-3, 3)]:
        for dx in range(-szerokosc, szerokosc + 1):
            ny_blokow = y + dy
            nx_blokow = x + dx
            if 0 <= ny_blokow < WYSOKOSC_SWIATA:
                if swiat[ny_blokow][nx_blokow] != "drewno":
                    swiat[ny_blokow][nx_blokow] = "liscie"

def nudne_osadzenie_drzewa(swiat):
    for x in range(4,SZEROKOSC_SWIATA - 4):
        for y in range(4 , WYSOKOSC_SWIATA):
            if swiat[y][x] == "trawa":
               losowe = random.randint(1, 15)
               if losowe == 5:
                nudne_generowanie_drzewa(swiat, x, y)
               break
    return swiat

def generowanie_rud_Maczeja_i_Alka(swiat):
# R.I.P Macieja_generowanie_wungla i Alka_generowanie_diaxa zm. 24 03 2026
    for x in range(SZEROKOSC_SWIATA):
        for y in range(WYSOKOSC_SWIATA):
            if swiat[y][x] == "kamien":
                glembokosc = y - POZIOM_TERENU
                if glembokosc >= 16 and random.randint(1, 200) == 1:
                    swiat[y][x] = "zelazo"
                if glembokosc >= 64 and random.randint(1, 9999) == 1:
                    swiat[y][x] = "red_stone"
                if random.randint(1, 60) == 1:
                    swiat[y][x] = "wungiel"
                if glembokosc >= 100 and random.randint(1, 1000) == 1:
                    swiat[y][x] = "diaxy"

    return swiat
def generuj_swiat_minecraft():
    swiat = stworzenie_pustego_swiata()
    swiat = generator_terenu_A(swiat)
    swiat = nudne_osadzenie_drzewa(swiat)
    swiat = generowanie_rud_Maczeja_i_Alka(swiat)
    return swiat


if __name__ == "__main__":
    generuj_swiat_minecraft()
    swiat = generuj_swiat_minecraft()

# SYMBOLE = {
#     "powietrze": ".",
#     "trawa": "#",
#     "ziemia":"=",
#     "kamien":"@",  
#     "liscie":"!",
#     "drewno":"$",
#     "wungiel":"*"
#     }

# for wiersz in swiat:
#     linia = ""
#     for blok in wiersz:
#         linia += SYMBOLE[blok]
#     print(linia)


