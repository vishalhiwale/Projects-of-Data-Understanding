# -*- coding: utf-8 -*-
"""
Created on Thu Aug 21 21:39:16 2025

@author: vishal
"""

import pandas as pd

data = pd.read_csv('heart disease.csv')

data.shape # (303, 14)
data.columns
data.info()

'''there are total 14 column in the dataframe'''

# =============================================================================
# Data Understanding
# =============================================================================

# | Feature Name |        Type        |         Discription               | Relevance |
# |--------------|--------------------|-----------------------------------|-----------|
# | age          | Quanti, Descrete   | age of patient                    | Relevant  |
# | sex          | Qualit, Binary     | gender of patient                 | Relevant  |
# | cp           | Quanti, Descrete   | Chest pain type (1–4)             | Relevant  |
# | trestbps     | Quanti, Descrete   | BP at trest lavel                 | Relevant  |
# | chol         | Quanti, Descrete   | cholestrol measure                | Relevant  |
# | fbs          | Qualit, Binary     | Fasting blood sugar >120 mg/dl    | Relevant  |
# | restcg       | Qualit, Binary     | Resting ECG results (0–2)         | Relevant  |
# | thalach      | Quanti, Descrete   | Maximum heart rate achieved       | Relevant  |
# | exang        | Qualit, Binary     | Exercise induced angina (yes/no)  | Relevant  |
# | oldpeak      | Quanti, Continuous | ST depression induced by exercise | Relevant  |
# | slope        | Qualit, ternary    | Slope of ST segment               | Relevant  |
# | ca           | Qualit, Binary     | Number of major vessels (0–3)     | Relevant  |
# | thal         | Quanti, Descrete   | Thalassemia status                | Relevant  |
# | target       | Qualit, Binary     | patient have heart disease ?      | Relevant  |
