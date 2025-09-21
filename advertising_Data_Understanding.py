# -*- coding: utf-8 -*-
"""
Created on Wed Aug 20 22:11:06 2025

@author: vishal
"""

import pandas as pd

data = pd.read_csv('advertising.csv')
data.head()

data.info()

# =============================================================================
# Data Understanding
# =============================================================================

# | Feature Name      | Type                     | Description             | Relevance  |
# |-------------------|--------------------------|-------------------------|------------|
# | Daily_Time_ Spent | Quantitative, Continuous | daily time spent on the | Relevance  |
# | _on _site         |                          | site by the user        |            |
# |-------------------|--------------------------|-------------------------|------------|
# | Age               | Quantitative, Descrete   | age of the user         | Relevance  |
# |-------------------|--------------------------|-------------------------|------------|
# | Area_Income       | Quantitative, Continuous | income of the user      | Relevance  |
# |-------------------|--------------------------|-------------------------|------------|
# | Daily Internet    | Quantitative, Continuous | daily internet uasge of | Relevance  |
# | Usage             |                          | the user on the site    |            |
# |-------------------|--------------------------|-------------------------|------------|
# | Ad_Topic_Line     | Qualitative, Nominal     | Advertise Topic Line    | Relevance  |
# |-------------------|--------------------------|-------------------------|------------|
# | City              | Qualitative, Nominal     | city where user lived   | Relevance  |
# |                   |                          | or uses the site        |            |
# |-------------------|--------------------------|-------------------------|------------|
# | Male              | Qualitative, Binary      | user is male or not 1   | Relevant   |
# |                   |                          | for male, 0 for female  |            |
# |-------------------|--------------------------|-------------------------|------------|
# | Country           | Qualitative, Nominal     | where user uses or live | Relevant   |
# |-------------------|--------------------------|-------------------------|------------|
# | Timestamp         | Qualitative, Nominal     | Time stamp of A  Lien   | Relevant   |
# |-------------------|--------------------------|-------------------------|------------|
# | Clicked_on_Ad     | Qualitative, Binary      | shows that the person   | Relevant   |
# |                   |                          | clicked on ad or not    |            |
# |-------------------|--------------------------|-------------------------|------------|