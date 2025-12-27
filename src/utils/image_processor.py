from PIL import Image
import numpy as np

def resize_image(image, target_size):
    return image.resize(target_size, Image.ANTIALIAS)

def normalize_image(image):
    image_array = np.array(image)
    return (image_array - np.mean(image_array)) / np.std(image_array)

def convert_to_grayscale(image):
    return image.convert('L')