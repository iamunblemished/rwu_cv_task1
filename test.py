import cv2
import os

files = os.listdir('room_Dataset') 
print(files)

images = []

for i in files:
    loc = 'room_Dataset/'+ i
    image = cv2.imread('room_Dataset/'+ i)
    images.append(image)

poster1 = cv2.imread('Blade-Runner-Cityscape.jpg')
poster2 = cv2.imread('ukf69nfg5cm91.jpg')

cv2.imshow("bladerunner", poster1)
cv2.waitKey(0)


