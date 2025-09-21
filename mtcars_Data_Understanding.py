# -*- coding: utf-8 -*-
"""
Created on Thu Aug 21 22:00:36 2025

@author: vishal
"""

import pandas as pd

data = pd.read_csv('mtcars.csv')
data.head()

data.shape # (32, 11)
data.columns
data.info()

'''there are total 11 column in the dataset'''

# =============================================================================
# Data Understanding
# =============================================================================

# | Feature Name | Type               | Disrciption                             | Relevance |
# |--------------|--------------------|-----------------------------------------|-----------|
# | mpg          | Quanti, Continuous | Miles per gallon (efficiency)           | Relevance |
# | cyl          | Quanti, Descrete   | Number of cylinders                     | Relevance |
# | disp         | Quanti, Descrete   | Engine displacement (cu.in.)            | Relevance |
# | hp           | Quanti, Descrete   | Gross horsepower                        | Relevance |
# | drat         | Quanti, Continuous | Rear axle ratio                         | Relevance |
# | wt           | Quanti, Continuous | Weight of car (1000 lbs)                | Relevance |
# | qsec         | Quanti, Continuous | 1/4 mile time (sec)                     | Relevance |
# | vs           | Qualit, Binary     | Engine type (0 = V-shape, 1 = Straight) | Relevance |
# | am           | Qualit, Binary     | Transmission (0 = auto, 1 = manual)     | Relevance |
# | gear         | Quanti, Descrete   | Number of forward gears                 | Relevance |
# | crab         | Quanti, Descrete   | Number of carburetors                   | Relevance |
