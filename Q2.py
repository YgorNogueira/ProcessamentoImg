import cv2 as cv
import numpy as np
import os

def main():
    #leitura da imagem
    caminho = r"imagensDeEntrada/baboon_monocromatica.png"

    img = cv.imread(caminho, cv.IMREAD_GRAYSCALE)

    def correcao_gama(img, gamma):
        img_norm = img / 255.0

        img_gamma = img_norm ** (1.0 / gamma)

        img_gamma = np.clip(img_gamma * 255, 0, 255)

        return img_gamma

    gamma_15 = correcao_gama(img, 1.5)
    gamma_25 = correcao_gama(img, 2.5)
    gamma_35 = correcao_gama(img, 3.5)

    
    cv.imshow("Original", img)
    cv.imshow("Gamma = 1.5", gamma_15)
    cv.imshow("Gamma = 2.5", gamma_25)
    cv.imshow("Gamma = 3.5", gamma_35)

    cv.waitKey(0)
    cv.destroyAllWindows()

if __name__ == "__main__":
    main()  
        
