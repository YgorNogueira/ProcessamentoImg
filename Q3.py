import cv2 as cv

def main():

    img = cv.imread("imagensDeEntrada/baboon_monocromatica.png", cv.IMREAD_GRAYSCALE)

    T = 128

    # threshold + valor do limiar
    _, img_binaria = cv.threshold(img, T, 255, cv.THRESH_BINARY)

    cv.imshow("Original", img)
    cv.imshow("Binarizada", img_binaria)
    cv.waitKey(0)
    cv.destroyAllWindows()

if __name__ == "__main__":  
    main()