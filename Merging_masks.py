# -*- coding: utf-8 -*-
"""
Created on Fri Jun 13 14:16:08 2025

@author: cdubec
"""

from typing import List, Tuple

import numpy as np
import scipy.ndimage
from skimage.measure import label, regionprops
from skimage.segmentation import relabel_sequential
from imageio import imread
from tifffile import imsave
import os

#from base_logger import logger

"""
Code from https://github.com/sagar87/spatialproteomics
"""



def _remove_unlabeled_cells(segmentation: np.ndarray, cells: np.ndarray) -> np.ndarray:
    """
    Remove unlabeled cells from the segmentation mask.

    Parameters:
    ----------
    segmentation : np.ndarray
        The segmentation array representing the labeled cells.
    cells : np.ndarray
        The array of cell labels to keep.

    Returns:
    -------
    np.ndarray
        The updated segmentation array with unlabeled cells removed.
    """
    segmentation_copy = segmentation.copy()
    bool_mask = ~np.isin(segmentation_copy, cells)
    segmentation_copy[bool_mask] = 0

    return segmentation_copy


def _merge_segmentation(s1: np.ndarray, s2: np.ndarray, label1: int = 1, label2: int = 2, threshold: float = 1.0):
    """
    Merge two segmentation masks based on specified criteria.

    Parameters
    ----------
    s1 : numpy.ndarray
        First segmentation mask.
    s2 : numpy.ndarray
        Second segmentation mask.
    label1 : int
        Label for regions from the first mask in the final merged mask. Default is 1.
    label2 : int
        Label for regions from the second mask in the final merged mask. Default is 2.
    threshold : float, optional
        Threshold for area ratio of intersection over union for merging regions.
        Default is 1.0, meaning all regions from the second mask are merged.

    Returns
    -------
    numpy.ndarray
        Merged segmentation mask.
    dict
        Mapping of labels from the merged mask to the original labels.

    Notes
    -----
    This function assumes that `s1` and `s2` are 2D segmentation masks with integer labels.
    """
    s1 = s1.squeeze()
    s2 = s2.squeeze()
    

    n2, fmap, bmap = relabel_sequential(s2, offset=s1.max() + 1)
    s3 = s1.copy()
    s3[np.logical_and(n2 > 0, s1 == 0)] = n2[np.logical_and(n2 > 0, s1 == 0)] 
    
    p1 = regionprops(s1)
    p2 = regionprops(n2)
    p3 = regionprops(s3)

    l1 = [p.label for p in p1] 
    l2 = [p.label for p in p2]
    l3 = [p.label for p in p3]

    # compute intersections
    i1 = list(set(l1) & set(l3)) 
    i2 = list(set(l2) & set(l3)) 
    
    
    area_ratio = np.array([p.area for p in p3 if p.label in i2]) / np.array([p.area for p in p2 if p.label in i2])
    i2_above = np.array(i2)[area_ratio >= threshold]
    selected_cells = np.concatenate([np.array(i1), i2_above])

    clean_mask = _remove_unlabeled_cells(s3, selected_cells)
    final_mask, fmap, bmap = relabel_sequential(clean_mask)
    mapping = dict(zip([fmap[i] for i in selected_cells.astype(int)], [label1] * len(i1) + [label2] * len(i2_above)))

    return final_mask, mapping




directory_cellpose = '../..'
directory_mesmer = '../..' ## your image file should have the same names in both directories

output_directory = "../.."

for filename in os.listdir(directory_cellpose):
    if filename.endswith('.tiff'):
        
        print(filename)
        
        mask_cellpose_1 = np.array(imread(directory_cellpose+filename))

        mask_mesmer = np.array(imread(directory_mesmer+filename))
        
        
        test = _merge_segmentation(mask_cellpose_1,mask_mesmer,label1=1,label2=2,threshold=0.5)
        m = test[0]
        
        imsave(output_directory+filename,m)



