from PIL import Image
import numpy as np


timesToRun = 500



def compare_pixels(row1, col1, col2):
    redDiff = abs(int(pixels[row1, col1, 0]) - int(pixels[row1, col2, 0]))
    greenDiff = abs(int(pixels[row1, col1, 1]) - int(pixels[row1, col2, 1]))
    blueDiff = abs(int(pixels[row1, col1, 2]) - int(pixels[row1, col2, 2]))
    totalDiff = redDiff + greenDiff + blueDiff
    return totalDiff

image = Image.open('IMG_8794.jpg').convert("RGB") #image is opened and converted
pixels = np.array(image) #image is converted to numpy array
newPixels = np.zeros((pixels.shape[0], pixels.shape[1] - 1, 3), dtype=np.uint8) 

for x in range(timesToRun):
    if x > 0:
        pixels = newPixels.copy() 
        newPixels = np.zeros((pixels.shape[0], pixels.shape[1] - 1, 3), dtype=np.uint8)
    lowestPixelDiff = 100000

    #find best starting pixel
    for col in range(1,pixels.shape[1]):
        if col == 1:
            closestPixelInCol = 0
        if compare_pixels(0, col, closestPixelInCol) < lowestPixelDiff:
            lowestPixelDiff = compare_pixels(0, col, closestPixelInCol)
            closestPixelInCol = col
    newPixels[0] = np.delete(pixels[0], closestPixelInCol, axis=0)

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
                
        
        #print(f"Closest pixel in row {row} is {pixels[row, bestPixelCol]} with difference {lowestPixelDiff}")
        closestPixelInCol = bestPixelCol            
        #pixels[row, closestPixelInCol] = [255, 0, 0] #turns it red for testing
        newPixels[row] = np.delete(pixels[row], closestPixelInCol, axis=0) #adds row - boring pixel to new array
    print(timesToRun - x)
        
output_image = Image.fromarray(newPixels) #convert the numpy array back to an image
output_image.save('output_image.jpg') #save the output image
        