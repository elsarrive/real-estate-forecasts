# ImmoEliza — Real Estate Price Prediction  

[![Python](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/) [![Streamlit](https://img.shields.io/badge/streamlit-%3E%3D1.0-brightgreen)](https://streamlit.io/) [![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://www.apache.org/licenses/LICENSE-2.0) [![Scikit-Learn Pipeline](https://img.shields.io/badge/scikit--learn-pipeline-green.svg)](https://scikit-learn.org/)
[![XGBoost Model](https://img.shields.io/badge/xgboost-model-orange.svg)](https://xgboost.ai/)

A Streamlit application for predicting the sale price of a property based on its main characteristics.   
###  Have a try:
[![Azure Web App](https://img.shields.io/badge/Azure-Web%20App-blue?style=for-the-badge&logo=microsoftazure)](https://immoeliza-byhpdbbccgcyc3g5.francecentral-01.azurewebsites.net/) 
## Table of Contents

1. [Installation](#installation)  
2. [Project Structure](#project-structure)  
3. [Data Pre-processing](#data-pre-processing)  
4. [Model Training](#model-training)  
5. [Launching the Streamlit application](#launching-the-streamlit-application)  
6. [Azure configuration](#azure-configuration-optional)
7. [License](#license)

---
<a name="installation"></a>
## Installation

##### 1. Clone the repo
```bash
git clone https://github.com/votreOrg/ImmoEliza.git
cd ImmoEliza 
```
##### 2. Create and activate a virtual environment
```bash
python3 -m venv .venv
source .venv/bin/activate     # Mac/Linux
.venv\Scripts\activate        # Windows
```
##### 3. Install dependencies
```bash
pip install -r requirements.txt
```
##### 4. (Optional) Create a .env file for Azure
```bash
cp .env.example .env
# then edit .env to place your AZURE_CONNECTION_STRING
```
---
<a name="project-structure"></a>
## Project structure
<pre>
├── app.py                          # Streamlit interface                 
├── requirements.txt      
├── .env.example          
├── model/
    └── model_pip.py                # Functions for evaluation / load / save model
    └── train_model.py              # Script for training / evaluating / saving the model
│   └── pipeline_final.pkl          # Trained pipeline (after train_model.py)  
├── data/  
│   └── dataset_to_preprocess.csv  
├── processing/  
        ├── pipelines.py            # Creation of sklearn pipelines
│       ├── preprocessing.py        # Imputers, bool transform, drop rows…  
│       └── transformers.py         # EPCtransformer, OneHotTransformer, MappingTransformer               
├── config/
    └── config.py                   # Lists and dictionnary of columns (mappings, to drop, numerical / categorical columns,...)
└── LICENSE
</pre>

---
<a name="data-pre-processing"></a>
## Data pre-processing
The cleaning and imputation steps are defined in:

#### 1) processing/preprocessing.py 
###### • bool_transform: conversion of booleans to 0/1  
###### • num_zero_imputer :         imputation by 0  
###### • NumMedianImputer: imputation by the median (+ save the median in a dictionnary)  
###### • NumConditionalImputer : imputation by 0 or median depending on the presence of an attribute.

###### • drop_rows : removal of unnecessary columns  

#### 2) processing/transformers.py  
###### • MappingTransformer : maps ordinal categories (subtype, condition, etc.)  
###### • EPCtransformer : replaces missing EPC scores/outliers with the regional mode    
###### • OneHotTransformer : one-hot encoding of categorical columns  
  
 The complete pre-processing pipeline is created in pipelines.py via create_preprocessing_pipeline().

<a name="model-training"></a>
## Model training

1) Place your CSV dataset (data/dataset_to_preprocess.csv).  
2) Run :
```bash
python train_model.py 
```
This will:

- load and split train/test (80/20)  
- assemble the complete pipeline (create_full_pipeline())  
- fit XGBRegressor (3,000 trees, lr=0.05, subsample=0.8)  
- evaluate (R², MAE, RMSE, RAE)  
- save the trained pipeline in model/pipeline_final.pkl

<a name="launching-the-streamlit-application"></a>
## Lauch streamlit application 

### 1) In local (for development):
``` bash
streamlit run app.py
```
The interface will allow you to enter all the characteristics of the property and obtain a price prediction directly.

### 2) In production (hosted on Azure)
The application is deployed here:  
#### https://immoeliza-byhpdbbccgcyc3g5.francecentral-01.azurewebsites.net/  
End users can visit this URL directly, without launching anything on their machine.
<a name="azure-configuration-optional"></a>
## Azure configuration (optional)
The pipeline loader (model_pip.py) can retrieve the model from Azure Blob Storage.  

1) Add the following to your .env: 
``` bash
AZURE_CONNECTION_STRING="DefaultEndpointsProtocol=…;AccountName=…;AccountKey=…;EndpointSuffix=core.windows.net"
```
2) In app.py, pass local=False to load_pipeline() to download the pipeline:  
``` load_pipeline(local=False) ```

<a name="license"></a>
## License 
This project is licensed under Apache 2.0. See the <a href="https://github.com/elsarrive/real-estate-forecasts/blob/master/LICENSE">LICENSE </a> file.