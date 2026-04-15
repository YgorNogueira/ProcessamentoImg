import cv2 as cv
import numpy as np
import os

def main():
    caminho = "imagensDeEntrada/baboon_monocromatica.png"

    img = cv.imread(caminho, cv.IMREAD_GRAYSCALE)

    cv.imshow("Imagem Original", img)
    cv.waitKey(0)

    # bits 
    m = 8

    for k in range(m):
        bit_plane = (img >> k) & 1

        bit_plane = (bit_plane * 255).astype(np.uint8)

        cv.imshow(f"Plano de bits {k}", bit_plane)
        cv.waitKey(0)

    cv.destroyAllWindows()

if __name__ == "__main__":
    main()