import cv2 as cv
import numpy as np
import os

def main():
    #leitura da imagem
    caminho = r"imagensDeEntrada/city.png"

    img = cv.imread(caminho, cv.IMREAD_GRAYSCALE)

    if img is None:
        print("Erro ao carregar a imagem. Caminho:", os.path.abspath(caminho))
        return

    def q1A():
        cv.imshow("Imagem Original", img)
        cv.waitKey(0)

    def q1B():
        negativo = 255 - img
        cv.imshow("Imagem Negativa", negativo)
        cv.waitKey(0)

    def q1C():
        espelho_vertical = cv.flip(img, 1)
        cv.imshow("Espelho Vertical", espelho_vertical)
        cv.waitKey(0)

    def q1D():
        img_min = img.min()
        img_max = img.max()
        img_100_200 = (((img - img_min) / (img_max - img_min)) * 100 + 100).astype(np.uint8)
        cv.imshow("Intervalo [100,200]", img_100_200)
        cv.waitKey(0)

    def q1E():
        img_linhas = img.copy()
        img_linhas[0::2] = img_linhas[0::2, ::-1]
        cv.imshow("Linhas pares invertidas", img_linhas)
        cv.waitKey(0)

    def q1F():
        img_metade = img.copy()
        h = img.shape[0]
        metade = h // 2
        img_metade[metade:] = img[:metade][::-1]
        cv.imshow("Metade inferior espelhada", img_metade)
        cv.waitKey(0)

    q1A()
    q1B()
    q1C()
    q1D()
    q1E()
    q1F()

    cv.destroyAllWindows()

if __name__ == "__main__":
    main()