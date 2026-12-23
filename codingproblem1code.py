from PIL import Image
import numpy as np

image = Image.open('IMG_8794.jpg').convert("RGB") #image is opened and converted
pixels = np.array(image) #image is converted to numpy array

print(pixels.shape) #prints the shape of the numpy array

def compare_pixels(row1, col1, col2):
    redDiff = abs(int(pixels[row1, col1, 0]) - int(pixels[row1, col2, 0]))
    greenDiff = abs(int(pixels[row1, col1, 1]) - int(pixels[row1, col2, 1]))
    blueDiff = abs(int(pixels[row1, col1, 2]) - int(pixels[row1, col2, 2]))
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
    

for row in range(1,pixels.shape[0]): #iterate through each row of the image
    lowestPixelDiff = 100000 
    
    #area to iterate, prevent sticking to the edge
    leftCol = max(closestPixelInCol - 1, 0) 
    rightCol = min(closestPixelInCol + 1, pixels.shape[1] - 1)
    
    for col in range(leftCol, rightCol + 1): 
        if col == closestPixelInCol: #do not compare to itself or it will always win
            continue
        if compare_pixels(row, col, closestPixelInCol) < lowestPixelDiff:
            lowestPixelDiff = compare_pixels(row, col, closestPixelInCol)
            bestPixelCol = col
            
    #update col
    print(f"Closest pixel in row {row} is {pixels[row, bestPixelCol]} with difference {lowestPixelDiff}")
    closestPixelInCol = bestPixelCol            
    pixels[row, closestPixelInCol] = [255, 0, 0]
            
    
output_image = Image.fromarray(pixels) #convert the numpy array back to an image
output_image.save('output_image.jpg') #save the output image
    