import cv2 as cv
import numpy as np
import os

def main():
    caminho = "imagensDeEntrada/baboon_monocromatica.png"

    img = cv.imread(caminho, cv.IMREAD_GRAYSCALE)

    h, w = img.shape

    bh, bw = h // 4, w // 4

    blocos = []

    for i in range(4):
        for j in range(4):
            bloco = img[i*bh:(i+1)*bh, j*bw:(j+1)*bw]
            blocos.append(bloco)

    ordem = [
        [6, 11, 13, 3],
        [8, 16, 1, 9],
        [12, 14, 2, 7],
        [4, 15, 10, 5]
    ]

    mosaico = np.zeros_like(img)

    for i in range(4):
        for j in range(4):
            idx = ordem[i][j] - 1  
            mosaico[i*bh:(i+1)*bh, j*bw:(j+1)*bw] = blocos[idx]

    cv.imshow("Imagem Original", img)
    cv.imshow("Mosaico 4x4", mosaico)

    cv.waitKey(0)
    cv.destroyAllWindows()

if __name__ == "__main__":
    main()