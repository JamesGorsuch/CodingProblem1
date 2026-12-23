from PIL import Image
import numpy as np

image = Image.open('IMG_8794.jpg').convert("RGB") #image is opened and converted
pixels = np.array(image) #image is converted to numpy array

print(pixels.shape) #prints the shape of the numpy array

closestPixelInCol = pixels.shape[1] // 2 #initialize the closest pixel in the column to be the middle pixel of the image

for row in range(pixels.shape[0]): #iterate through each column of the image
    for col in range(closestPixelInCol - 1, closestPixelInCol + 1): #can only check the closest pixel in the column and the pixel to the left and right
        if (col == 0): #if the column is the first column set the closest pixel to the first pixel in the column
            closestPixelInCol = col
        if (pixels[row, col, 0] - pixels[row, col - 1, 0]) < pixels[row, closestPixelInCol, 0] - pixels[row, closestPixelInCol - 1, 0]: 
            closestPixelInCol = col
            pixels[row, closestPixelInCol] = [255, 0, 0] #change the pixel to red (testing)
            print(f"Closest pixel in row {row} for column {col} is {pixels[row, col]}") #print the closest pixel in the row for the current column
    
    
output_image = Image.fromarray(pixels) #convert the numpy array back to an image
output_image.save('output_image.jpg') #save the output image
    