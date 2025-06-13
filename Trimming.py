

# -*- coding: utf-8 -*-
"""
Created on Tue Oct 29 11:53:20 2024

@author: cdubec
"""

import os
from imageio import imread
import numpy as np
from tifffile import imsave
import scipy
from skimage import morphology

import cv2


def remove_isolated_pixels(mask): 
    """
    Code from: https://stackoverflow.com/questions/46143800/removing-isolated-pixels-using-opencv
    """
    binary_map = (mask > 0).astype(np.uint8)
    connectivity = 8

    output = cv2.connectedComponentsWithStats(binary_map, connectivity, cv2.CV_32S)

    num_stats = output[0]
    labels = output[1]
    stats = output[2]

    new_image = binary_map.copy()

    for label in range(num_stats):
        if stats[label,cv2.CC_STAT_AREA] <=2 :
            new_image[labels == label] = 0
    
    colored_new_image = new_image*mask
    return colored_new_image

def erosion_no_condition(mask,nbre_pixel):
        final_mask = remove_isolated_pixels(scipy.ndimage.binary_erosion(mask,iterations=nbre_pixel))*mask
        
        values = np.delete(np.unique(mask),0)
        for k in values:
            if np.count_nonzero(mask == k) < 150:
                loc = np.transpose(np.where(mask == k))
                for i,j in loc:
                    final_mask[i,j]=mask[i,j]
                
        final_mask = morphology.remove_small_objects(final_mask, min_size=10, out=final_mask)
        return(final_mask)
    
    
    
directory_input = '../..' ## Add your directory where your masks to trimm are
directory_output = '../..' ## Add your directory where you want to save your trimmed masks

pixel_to_trim = 1 ## you can change the number of pixel you want to trimm from every cell

for filename in os.listdir(directory_input):
    if filename.endswith('.tiff'):
        print(filename)
        
        mask = np.array(imread(directory_input+filename))


        imsave(directory_output+filename,erosion_no_condition(mask,pixel_to_trim)) 

    

