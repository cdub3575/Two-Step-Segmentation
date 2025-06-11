# Two-Step-Segmentation

 

### Install Docker following instructions, we then use the CLI usage 

steinbock preprocess imc panel 

After that stage you can modify the panel.csv created to choose which markers you want to use ofr the Mesmer segmentation (we advice to not use the markers that will be used for the Cellpose segmentation) 

 

steinbock preprocess imc images --hpf 50 

Extraction from raw imagesn creating tiff images 

 

## Segmentation with Mesmer

steinbock segment deepcell –minmax 

Created a files with all the Mesmer masks. After this step you pause, take a deep breath and go to Cellpose  

Environnement 

 

## Create a virtual environment and install Cellpose in it. 

Ours: Python 3.9.20 and Cellpose 3.0 

## Cellpose Segmentation 

 

If need to create a new marker by merging min-max normalized markers : code 

To fine-tuned: Training — cellpose 3.1.1.1-23-g9854949 documentation 

Launch Cellpose on your images, try different paramters, if you have manullay annotated images to compare to them, you can use themetrics of the Stardist packe to compare the different parameters stardist.matching GitHub - stardist/stardist: StarDist - Object Detection with Star-convex Shapes,  matching_metrics.py · GitHub 

  

Optional: is when you visualize the masks on your images*, you think the cells are too big you can use this code to trim all the cells by x cells (again in you have manually annotated image you can use metrics to determine by how many you should trim your cells) code rognage  

 

ImageJ, BIOP plugin -> Image Analysis -> ROIs -> Label Images to ROIs and add the created ROIs  

## Merging  

Change the name of the “masks” folder into masks_Mesmer 

Put in the same repositeroy the folder with the Cellpose masks  

You can choose the thershold you want for the maximum overlap allowed to keep a cell from Mesmer whan you add a Cellpose masks on top. 

 

If you do multiple rounds of Cellpose you can add them to the Mesmer into a specfic order in case there is overlap between the Cellpose masks.  

Faire code merging propre 

 

Make sure your new masks from the merging are in a folder named masks, so the STeinbock pipeline will extract the information on the cell based level from these masks.  

## Extract individual cell informations  

 Object measurement 

steinbock measure intensities 

steinbock measure regionprops 

steinbock measure neighbors --type expansion --dmax 4 

 

End of Steinbock 

 

## ImcRtools to analyse 
