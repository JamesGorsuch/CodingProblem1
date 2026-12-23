from PIL import Image
import numpy as np

image = Image.open('IMG_8794.jpg').convert("RGB") #image is opened and converted
pixels = np.array(image) #image is converted to numpy array

print(pixels.shape) #prints the shape of the numpy array
