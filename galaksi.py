import numpy as np
import pygame 

EN,BOY = 720, 900
TAM_TUR = 2 * np.pi
rastgele = np.random.default_rng(7)
MOR = np.array([150, 70, 255])
MAVI = np.array([60, 140, 255])
PEMBE = np.array([255, 90, 190])
KREM = np.array([255, 225, 205])

def ciz(tuval, x,y,z,renk,guc):
    egim = 0.35
    y2 = y * np.cos(egim) - z * np.sin(egim)
    z2 = y * np.sin(egim) + z * np.cos(egim)
    buyutme = 1150 / (6 - z2) 
    px = (EN / 2 + x * buyutme).astype(int)
    py = (BOY * 0.70 - y2 * buyutme).astype(int)
    icerde = (px >= 0) & (px < EN) & (py >= 0) & (py < BOY)
    isik = renk * np.reshape(guc, (-1, 1))
    np.add.at(tuval, (px[icerde], py[icerde]), isik[icerde])


def sise_yap(tuval):
    
    for i in range(350):
        px = rastgele.integers(0, EN)
        py = rastgele.integers(0, BOY)
        tuval[px, py] = rastgele.integers(40, 170)
    n = 60000
    y = rastgele.uniform(-1, 0.96, n)
    aci = rastgele.uniform(0, TAM_TUR, n)
    r = np.sqrt(1 - y ** 2)
    x, z = r * np.cos(aci), r * np.sin(aci)
    kenar = 1 - np.abs(z * np.cos(0.35) + y * np.sin(0.35))
    renk = np.tile([150, 190, 255], (n, 1))
    ciz(tuval, x, y, z, renk, 0.03 + 0.4 * kenar ** 4)
    n = 14000
    y = rastgele.uniform(0.96, 1.75, n)
    aci = rastgele.uniform(0, TAM_TUR, n)
    x, z = 0.28 * np.cos(aci), 0.28 * np.sin(aci)
    renk = np.tile([150, 190, 255], (n, 1))
    ciz(tuval, x, y, z, renk, 0.03 + 0.35 * np.abs(np.cos(aci)) ** 8)

    n = 5000
    aci = rastgele.uniform(0, TAM_TUR, n)
    r = rastgele.uniform(0.28, 0.33, n)
    x, z = r * np.cos(aci), r * np.sin(aci)
    y = np.full(n, 1.75)
    renk = np.tile([190, 215, 255], (n, 1))
    ciz(tuval, x, y, z, renk, 0.4)

def top_yap(n):

    nokta = rastgele.normal(size=(n, 3))
    return nokta / np.linalg.norm(nokta, axis=1, keepdims=True)


DAMLA = top_yap(1500)


def damla_ciz(tuval, t):
    if t < 1.6:
        x = DAMLA[:, 0] * 0.05
        y = DAMLA[:, 1] * 0.07 + 2.5 - 2.5 * (t / 1.6) ** 2
        z = DAMLA[:, 2] * 0.05
        renk = np.tile([200, 170, 255], (1500, 1))
        ciz(tuval, x, y, z, renk, 0.7)
def karistir(renk1, renk2, oran):

    oran = np.clip(oran, 0, 1).reshape(-1, 1)
    return renk1 * (1 - oran) + renk2 * oran


N = 45000
G_R = 0.88 * rastgele.random(N) ** 0.75
G_KOL = rastgele.integers(0, 3, N) * TAM_TUR / 3
G_ACI = G_KOL + G_R * 5 + rastgele.normal(0, 0.28, N)
G_Y = rastgele.normal(0, 0.05, N) * (1.2 - G_R)
G_GUC = rastgele.uniform(0.06, 0.42, N)

G_RENK = karistir(PEMBE, MOR, G_R * 2.6)
G_RENK = karistir(G_RENK, MAVI, G_R * 2.2 - 0.9)
G_RENK = karistir(KREM, G_RENK, G_R * 5)
def galaksi_ciz(tuval, t):
    dogum = np.clip((t - 1.6 - G_R * 2.5) / 1.8, 0, 1)
    dogum = dogum * dogum * (3 - 2 * dogum)
    r = G_R * dogum
    aci = G_ACI - t * 0.55 + (1 - dogum) * 5
    x, z = r * np.cos(aci), r * np.sin(aci)
    ciz(tuval, x, G_Y * dogum, z, G_RENK, G_GUC * (dogum > 0))
GEZEGEN = top_yap(1800)
GEZEGENLER = [
    (0.42, 0.09, 0.95, [255, 170, 110]),
    (0.62, 0.13, 0.70, [90, 220, 255]),
    (0.80, 0.08, 0.50, [255, 120, 210]),
]


def gezegen_ciz(tuval, t):
    buyume = np.clip((t - 5) / 1.5, 0, 1)
    isik = np.clip(GEZEGEN @ np.array([-0.5, 0.7, 0.5]), 0.05, 1)
    for uzaklik, boyut, hiz, renk in GEZEGENLER:
        aci = uzaklik * 9 - t * hiz
        nokta = GEZEGEN * boyut * buyume
        x = nokta[:, 0] + uzaklik * np.cos(aci)
        y = nokta[:, 1] + 0.25
        z = nokta[:, 2] + uzaklik * np.sin(aci)
        renkler = np.tile(renk, (1800, 1))
        ciz(tuval, x, y, z, renkler, isik * 0.4 * (buyume > 0))


M = 22000
T_YOL = rastgele.random(M)
T_KOL = rastgele.integers(0, 2, M) * np.pi + rastgele.normal(0, 0.35, M)
T_YAY = rastgele.uniform(0.25, 1, M)


def tasma_ciz(tuval, t):
    yol = (T_YOL + t * 0.07) % 1
    var = yol < (t - 7) * 0.16
    disari = np.clip((yol - 0.45) / 0.55, 0, 1)
    y = 0.1 + 1.75 * np.clip(yol / 0.45, 0, 1) + 0.45 * disari ** 0.6
    r = 0.2 * T_YAY + 1.3 * disari ** 1.2 * (0.6 + 0.4 * T_YAY)
    aci = T_KOL + yol * 9 - t * 0.5
    x, z = r * np.cos(aci), r * np.sin(aci)
    renk = karistir(PEMBE, MOR, yol * 2)
    renk = karistir(renk, MAVI, disari * 1.3)
    ciz(tuval, x, y, z, renk, 0.45 * np.sin(np.pi * yol) * var)

def main():
    pygame.init()
    ekran = pygame.display.set_mode((EN, BOY))
    pygame.display.set_caption("Şişede Galaksi")
    saat = pygame.time.Clock()

    sabit = np.zeros((EN, BOY, 3), dtype=np.float32)
    sise_yap(sabit)

    t = 0
    acik = True
    while acik:
        for olay in pygame.event.get():
            if olay.type == pygame.QUIT:
                acik = False
            if olay.type == pygame.KEYDOWN and olay.key == pygame.K_SPACE:
                t = 0

        tuval = sabit.copy()
        damla_ciz(tuval, t)
        galaksi_ciz(tuval, t)
        gezegen_ciz(tuval, t)
        tasma_ciz(tuval, t)

        resim = np.clip(tuval, 0, 255).astype(np.uint8)
        pygame.surfarray.blit_array(ekran, resim)
        for bol in (4, 14):
            kucuk = pygame.transform.smoothscale(ekran, (EN // bol, BOY // bol))
            buyuk = pygame.transform.smoothscale(kucuk, (EN, BOY))
            ekran.blit(buyuk, (0, 0), special_flags=pygame.BLEND_RGB_ADD)
        pygame.display.flip()
        t += saat.tick(30) / 1000
    pygame.quit()

if __name__ == "__main__":
    main()
