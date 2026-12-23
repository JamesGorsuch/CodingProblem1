from PIL import Image
import numpy as np

image = Image.open('IMG_8794.jpg').convert("RGB") #image is opened and converted
pixels = np.array(image) #image is converted to numpy array

print(pixels.shape) #prints the shape of the numpy array

closestPixelInRow = pixels.shape[0] // 2 #initialize the closest pixel in the row to be the middle pixel of the image

for col in range(pixels.shape[1]): #iterate through each column of the image
    for row in range(closestPixelInRow - 1, closestPixelInRow + 1): 
        if (row == 0): #if the row is the first row, set the closest pixel to the first pixel in the row
            closestPixelInRow = row
        if (pixels[row, col, 0] - pixels[row, col - 1, 0]) < pixels[closestPixelInRow, col, 0] - pixels[closestPixelInRow, col - 1, 0]: 
            closestPixelInRow = row
            pixels[closestPixelInRow, col] = [255, 0, 0] #change the pixel to red (testing)
            print(f"Closest pixel in row {closestPixelInRow} for column {col} is {pixels[closestPixelInRow, col]}") #print the closest pixel in the row for the current column
    
    
output_image = Image.fromarray(pixels) #convert the numpy array back to an image
output_image.save('output_image.jpg') #save the output image
    