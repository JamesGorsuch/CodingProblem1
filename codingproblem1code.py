from PIL import Image
import numpy as np

image = Image.open('IMG_8794.jpg').convert("RGB") #image is opened and converted
pixels = np.array(image) #image is converted to numpy array

print(pixels.shape) #prints the shape of the numpy array

closestPixelInRow = 0

for col in range(pixels.shape[1]): 
    for row in range(pixels.shape[0]): 
        if (pixels[row, col].shape[0] - pixels[row, col - 1].shape[0]) < closestPixelInRow:
            closestPixelInRow = row
    pixels[closestPixelInRow, col] = [0, 0, 0] #change the pixel to black (testing)
    
output_image = Image.fromarray(pixels) #convert the numpy array back to an image
output_image.save('output_image.jpg') #save the output image
    