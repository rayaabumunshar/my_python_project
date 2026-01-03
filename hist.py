import numpy as np
import cv2
import matplotlib.pyplot as plt

def newImage(img):
    hist, _ =np.histogram(img.flatten(),bins=256,range=(0,256))
    cdf= np.zeros(256,dtype=float)
    sum=0
    n=img.size
     
    for i in range(256):
        sum+=hist[i]
        cdf[i]=sum/n
     
    lut = np.zeros(256, dtype=np.uint8)
     
    for i in range(256):
        lut[i]=np.round(255*cdf[i])    
     
    rows, cols = img.shape
    new_img = np.zeros((rows, cols), dtype=np.uint8)
     
    for i in range(rows):
        for j in range(cols):
            new_img[i,j]=lut[img[i,j]]
     
    new_hist, _ =np.histogram(new_img.flatten(),bins=256,range=(0,256))
    return new_img,hist,new_hist   
 
 
img = cv2.imread(r"C:\Users\ncc\Downloads\night.png", cv2.IMREAD_GRAYSCALE)
new_img,hist_before,hist_after = newImage(img)
 
if img is None:
    print("Image not loaded")
    exit()
 
cv2.imshow("Original", img)
cv2.imshow("Equalized", new_img)
cv2.waitKey(0)
cv2.destroyAllWindows()
 
plt.plot(hist_before)
plt.title("Original image histogram")
plt.show()
 
plt.plot(hist_after)
plt.title("Equalized image histogram")
plt.show()
