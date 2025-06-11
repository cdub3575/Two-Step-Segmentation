# -*- coding: utf-8 -*-
"""
Created on Wed Jun 11 14:20:21 2025

@author: cdubec
"""

# -*- coding: utf-8 -*-
"""
Created on Tue Apr  8 14:24:05 2025

@author: cdubec
"""

import numpy as np
import matplotlib.pyplot as plt

from stardist.matching import matching
from stardist.plot import render_label, render_label_pred 
from imageio import imread
import os

import statistics as s
import pandas as pd



## We use the Stardist package to compute different metrics (F1 score, Precision, Recall)
## We compute these metrics for IoU between 0.1 and 0.9 and create a curve to the mean a standard error 



mean_f_score = {}
mean_precision = {}
mean_recall = {}
mean_accuracy = {}


sd_f_score = {}
sd_precision = {}
sd_recall = {}
sd_accuracy = {}


path_mask_ref = '' ## path where your reference masks are 
path_mask_to_evaluate = ''##○ path where your masks to evaluated are 
## make sure the images have the same names in both directory 


methods = {} ## A dictonary to put all the path for your different methods to evaluated (for instanc edifferent parameters options for Cellpose)
methods['Parameters_option1'] = '../..'
methods['Parameters_option2'] = '../..'

images = os.listdir(path_mask_to_evaluate) ## list of the files

thresholds = [0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9] ## The IoU thresholds

for i in methods: 
    print(i)
    mean_f_score[i]  = []
    mean_precision[i]  = []
    mean_recall[i]  = []
    mean_accuracy[i]  = []
    
    sd_f_score[i]  = []
    sd_precision[i]  = []
    sd_recall[i]  = []
    sd_accuracy[i]  = []

for t in thresholds:
    print(t)

    
    for i in methods:
        print(i)
        
        prec = []
        rec = []
        acc = []
        f1 = []
        for im in images:
        #for im in test:
            print(im)
            img_ref = np.array(imread(path_mask_ref+im))
            
        
            im_comp = np.array(imread(methods[i]+im))

              
            res = matching(img_ref, im_comp, thresh=t)
            
            prec += [res[5]]
            rec += [res[6]]
            acc += [res[7]]
            f1 += [res[8]]
         
        mean_f_score[i] += [s.mean(f1)]
        mean_precision[i] += [s.mean(prec)]
        mean_recall[i] += [s.mean(rec)]
        mean_accuracy[i] += [s.mean(acc)]
        
        
        sd_f_score[i] += [s.stdev(f1)]
        sd_precision[i] += [s.stdev(prec)]
        sd_recall[i] += [s.stdev(rec)]
        sd_accuracy[i] += [s.stdev(acc)]
    
    
    

    

data =[]
        
for i in mean_f_score: 
    
    ## Computing the mean and standar error for F1-score at 0.5 threshold and mean between 0.5 and 0.9 threshold (same for Precision and Recall)
    
    f_05 = round(mean_f_score[i][4],4 )
    f_05_sd = round(sd_f_score[i][4],4 )  
    f_mu = round(np.mean(mean_f_score[i][5:len(thresholds)]),4 )
    f_mu_sd = round(np.std(mean_f_score[i][5:len(thresholds)]),4 )
    
    p_05 = round(mean_precision[i][4]  ,4 )
    p_05_sd = round(sd_precision[i][4] ,4 )
    p_mu = round(np.mean(mean_precision[i][5:len(thresholds)]),4 )
    p_mu_sd = round(np.std(mean_precision[i][5:len(thresholds)]),4 )

    r_05 = round(mean_recall[i][4]  ,4 )
    r_05_sd = round(sd_recall[i][4],4 )
    r_mu = round(np.mean(mean_recall[i][5:len(thresholds)]),4 )
    r_mu_sd = round(np.std(mean_recall[i][5:len(thresholds)]),4 )

    row = [i,f_05,f_05_sd,
           f_mu,f_mu_sd,
           p_05,p_05_sd,
           p_mu,p_mu_sd,
           r_05,r_05_sd,
           r_mu,r_mu_sd]
    data.append(row)   
    
df = pd.DataFrame(data)    
df = df.rename(columns={0 : "Segmentation" , 1 : "F1_0.5" ,2: "F1_0.5_sd" ,
                        3 :"F1_mu",4 :"F1_mu_sd", 5 : "Precision_0.5", 6: "Precision_0.5_sd" ,
                        7 :"Precision_mu",8 :"Precision_mu_sd",
                        9 : "Recall_0.5" ,10 : "Recall_0.5_sd" , 11 :"Recall_mu", 12 :"Recall_mu_sd"})


df.to_csv('.../comp_all_Stardist.csv')##♣ Change path to where you want to save the values
    
   
plt.figure(figsize=(14, 8))
for k in mean_f_score: ## change f_score in precision or recall 

    plt.plot(thresholds, np.array(mean_f_score[k]),marker='o',  label=k)
    plt.fill_between(thresholds, np.array(mean_f_score[k]) - np.array(sd_f_score[k]),
                    np.array( mean_f_score[k]) + np.array(sd_f_score[k]),  alpha=0.2)
    
    
plt.legend(loc='upper right', numpoints=1, prop={'size': 20})
plt.xlim(0.1,1)
plt.ylim(0,1)
plt.yticks(fontsize=20)
plt.xticks(fontsize=20)
plt.xlabel('IoU threshold',fontsize=20)
plt.ylabel('F1-score',fontsize=20)
plt.title("F1-score",fontsize=30)
plt.savefig('../F1_score.svg', bbox_inches='tight')## Change path
   
    


