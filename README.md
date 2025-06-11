# Two-Step-Segmentation

 
## Segmentation with Mesmer

### Installation

We used the Docker Steinbock to perform the segmentation with Mesmer algorithm.
To install Steinbock, please refer to the website: https://bodenmillergroup.github.io/steinbock/latest/install-docker/ 


### Docker usage

Follow the Steinbock instructions. Create the pannel : 
```steinbock preprocess imc panel```

After the "steinbock preprocess imc panel " step,  you can modify the panel.csv created to choose which markers you want to use ofr the Mesmer segmentation (we advice to not use the markers that will be used for the Cellpose segmentation). 

 Convert your images: steinbock preprocess imc images --hpf 50


For the Object Segmentation, we used the DeepCell method.

Once the masks from Mesmer are created, we then have th create the masks for the macrophages (or the other cell-type you want to segment with Cellpose)
 

## Segmentation with Cellpose 

### Create a conda virtual environment and install Cellpose in it. 

Our environment: Python 3.9.20 and Cellpose 3.0 (add a yml ????) 

## Cellpose Segmentation 

 ### Image Pre-processing

If you want to create a new marker by merging min-max normalized markers : code ...

### Optional: fine-tuning of a pre-trained Cellpos model 

Follow the instricutions in the Cellpose documentation : https://cellpose.readthedocs.io/en/latest/train.html 

### Segmentation

In your coda virtual env, use Cellpose command line to segment your images (the ones created by merging markers or just the channel you want to use), documentation : https://cellpose.readthedocs.io/en/latest/cli.html

For reference we used cyto2 model, without the nuclear information (only the cytoplasmic channel, creating by merging CD68 and CD163 channel in our case). For the parameters: diameter 17.0, cellprob_thershold -2.0 and flow_thershold 2.0
We recommand to try different parameters, if you have manually segmented ilages (reference) you can evaluate the results of the Cellpose segmentation using the stardist.matching function to compute F1-score, Precision, Recal... notebook ??


### Optional: Cellpose masks trimming 

Optional: if when you visualize the masks on your images*, you think the cells are too big you can use this code to trim all the cells by x cells (again in you have manually annotated image you can use metrics to determine by how many you should trim your cells) --> code rognage  

 To visualize the masks on your ImageJ, you can open your image and the masks in ImageJ, then using the BIOP package transfrom the masks into ROI and display the ROIs on your image.  BIOP plugin -> Image Analysis -> ROIs -> Label Images to ROIs and add the created ROIs  

## Merging Mesmer and Cellpose masks 

Change the name of the “masks” folder into masks_Mesmer 

Put in the same repositeroy the folder with the Cellpose masks  

You can choose the thershold you want for the maximum overlap allowed to keep a cell from Mesmer whan you add a Cellpose masks on top. 


If you do multiple rounds of Cellpose you can add them to the Mesmer into a specfic order in case there is overlap between the Cellpose masks.  

Make sure your new masks from the merging are in a folder named masks, so the STeinbock pipeline will extract the information on the cell based level from these masks.  


## Extract individual cell informations  

We go back to using the Steinbock docker. You should have a folder contining a img folder, the panel.csv and the images.csv created by Steinbock and a masks folder containing the masks created by merging the Cellpose and Mesmer segmentation. 

Do the step in "Object measurement" : https://bodenmillergroup.github.io/steinbock/latest/cli/measurement/ to create all the needed folders (regionprops, intensities, neighbors)

## ImcRtools to analyse 

We used the R package IMC Rtools to analyze the results of the segmentation : https://bodenmillergroup.github.io/IMCDataAnalysis/index.html 
