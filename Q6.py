import cv2 as cv
import numpy as np
import os

def main():
    # Caminhos das imagens
    caminho_A = "imagensDeEntrada/baboon_monocromatica.png"
    caminho_B = "imagensDeEntrada/butterfly.png"

    imgA = cv.imread(caminho_A, cv.IMREAD_GRAYSCALE)
    imgB = cv.imread(caminho_B, cv.IMREAD_GRAYSCALE)

    if imgA.shape != imgB.shape:
        return

    img_02_08 = cv.addWeighted(imgA, 0.2, imgB, 0.8, 0)
    img_05_05 = cv.addWeighted(imgA, 0.5, imgB, 0.5, 0)
    img_08_02 = cv.addWeighted(imgA, 0.8, imgB, 0.2, 0)

    cv.imshow("Imagem A", imgA)
    cv.imshow("Imagem B", imgB)
    cv.imshow("0.2*A + 0.8*B", img_02_08)
    cv.imshow("0.5*A + 0.5*B", img_05_05)
    cv.imshow("0.8*A + 0.2*B", img_08_02)

    cv.waitKey(0)
    cv.destroyAllWindows()

if __name__ == "__main__":
    main()