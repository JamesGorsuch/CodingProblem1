from PIL import Image
import numpy as np

image = Image.open('IMG_8794.jpg').convert("RGB") #image is opened and converted
pixels = np.array(image) #image is converted to numpy array

print(pixels.shape) #prints the shape of the numpy array

def compare_pixels(row, col, BestPixelCol):
    redDiff = abs(int(pixels[row, col, 0]) - int(pixels[row, BestPixelCol, 0]))
    greenDiff = abs(int(pixels[row, col, 1]) - int(pixels[row, BestPixelCol, 1]))
    blueDiff = abs(int(pixels[row, col, 2]) - int(pixels[row, BestPixelCol, 2]))
    totalDiff = redDiff + greenDiff + blueDiff
    return totalDiff

lowestPixelDiff = 100000

#find best starting pixel
for col in range(1,pixels.shape[1]):
    if col == 1:
        closestPixelInCol = 0
    if compare_pixels(0, col, closestPixelInCol) < lowestPixelDiff:
        lowestPixelDiff = compare_pixels(0, col, closestPixelInCol)
        closestPixelInCol = col
    

for row in range(pixels.shape[0]): #iterate through each column of the image
    lowestPixelDiff = 100000 #reset the lowest pixel difference for each row
    for col in range(closestPixelInCol - 1, closestPixelInCol + 1): #can only check the closest pixel in the column and the pixel to the left and right
        if compare_pixels(row, col, closestPixelInCol) < lowestPixelDiff:
            lowestPixelDiff = compare_pixels(row, col, closestPixelInCol)
            closestPixelInCol = col
            print(f"Closest pixel in row {row} for column {col} is {pixels[row, col]} with difference {lowestPixelDiff}") #print the closest pixel in the row for the current column
                
            pixels[row, closestPixelInCol] = [255, 0, 0] #change the pixel to red (testing)
            
    
output_image = Image.fromarray(pixels) #convert the numpy array back to an image
output_image.save('output_image.jpg') #save the output image
    