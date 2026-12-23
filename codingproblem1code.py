from PIL import Image
import numpy as np

image = Image.open('IMG_8794.jpg').convert("RGB") #image is opened and converted
pixels = np.array(image) #image is converted to numpy array

print(pixels.shape) #prints the shape of the numpy array

#find best starting pixel
for col in range(pixels.shape[1]):
    if col == 0:
        closestPixelInCol = col
    if pixels[0, col, 0] < pixels[0, closestPixelInCol, 0]: #find the pixel with the lowest red value in the first row
        closestPixelInCol = col
    

for row in range(pixels.shape[0]): #iterate through each column of the image
    for col in range(closestPixelInCol - 1, closestPixelInCol + 1): #can only check the closest pixel in the column and the pixel to the left and right
        if (pixels[row, col, 0] - pixels[row, col - 1, 0]) < pixels[row, closestPixelInCol, 0] - pixels[row, closestPixelInCol - 1, 0]: 
            closestPixelInCol = col
            print(f"Closest pixel in row {row} for column {col} is {pixels[row, col]}") #print the closest pixel in the row for the current column
                
            pixels[row, closestPixelInCol] = [255, 0, 0] #change the pixel to red (testing)
            
    
output_image = Image.fromarray(pixels) #convert the numpy array back to an image
output_image.save('output_image.jpg') #save the output image
    