# -*- coding: utf-8 -*-
"""
Created on Wed Jun 11 14:20:35 2025

@author: cdubec
"""


import os
from imageio import imread
import numpy as np
from tifffile import imsave


first_channel = 1 ## put the correct channel number of the first channel you want to merge 
second_channel = 2 ## put the correct channel number of the second channel you want to merge 
## you can add an third, fourth... channels

directory = '' ## add the directory to your images
output_directory = ''## add the directory where you want to save your new images 


for filename in os.listdir(directory):
    if filename.endswith('.tiff'): ##we loop over all the image sin the folder
        print(filename)

        img5 = imread(directory+filename) ## open the image
        
        for k in range(len(img5)): ## min-max nroamlization for every channel
            img5[k] = (img5[k] - np.min(img5[k])) / (np.max(img5[k]) - np.min(img5[k]))
                
            
        
        new = np.mean(np.array([img5[first_channel],img5[second_channel]]),axis=0)

        
        imsave(output_directory+filename, new)
