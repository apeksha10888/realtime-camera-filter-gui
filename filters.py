import cv2
import numpy as np


class Filters:

    def grayscale(self, img):
        return cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    def gaussian(self, img):
        return cv2.GaussianBlur(img, (15, 15), 0)

    def median(self, img):
        return cv2.medianBlur(img, 7)

    def bilateral(self, img):
        return cv2.bilateralFilter(img, 9, 75, 75)

    def canny(self, img):
        gray = self.grayscale(img)
        return cv2.Canny(gray, 100, 200)

    def negative(self, img):
        return cv2.bitwise_not(img)

    def hsv(self, img):
        return cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    def sharpen(self, img):
        kernel = np.array([[0,-1,0],
                           [-1,5,-1],
                           [0,-1,0]])
        return cv2.filter2D(img, -1, kernel)

    def emboss(self, img):
        kernel = np.array([[-2,-1,0],
                           [-1,1,1],
                           [0,1,2]])
        return cv2.filter2D(img, -1, kernel)

    def sepia(self, img):
        kernel = np.array([[0.272,0.534,0.131],
                           [0.349,0.686,0.168],
                           [0.393,0.769,0.189]])
        output = cv2.transform(img, kernel)
        return np.clip(output, 0, 255).astype(np.uint8)

    def binary(self, img):
        gray = self.grayscale(img)
        _, th = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
        return th

    def adaptive(self, img):
        gray = self.grayscale(img)
        return cv2.adaptiveThreshold(
            gray,255,
            cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY,11,2)

    def laplacian(self, img):
        gray = self.grayscale(img)
        lap = cv2.Laplacian(gray, cv2.CV_64F)
        return cv2.convertScaleAbs(lap)

    def sobel(self, img):
        gray = self.grayscale(img)
        sx = cv2.Sobel(gray, cv2.CV_64F,1,0)
        return cv2.convertScaleAbs(sx)

    def cartoon(self,img):
        gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
        gray=cv2.medianBlur(gray,5)
        edges=cv2.adaptiveThreshold(
            gray,255,
            cv2.ADAPTIVE_THRESH_MEAN_C,
            cv2.THRESH_BINARY,9,9)
        color=cv2.bilateralFilter(img,9,250,250)
        return cv2.bitwise_and(color,color,mask=edges)
