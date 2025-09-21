# -*- coding: utf-8 -*-
"""
Created on Wed Aug 20 23:07:36 2025

@author: vishal
"""

import pandas as pd

bank_data = pd.read_csv('bank_data.csv')
bank_data.head()

bank_data.columns
bank_data.info()

# | Feature Name    | Type                   | Description                | Relevance  |
# |-----------------|------------------------|----------------------------|------------|
# | age             | Quantitative, Descrete | age of customer            | Relevant   |
# | default         | Qualitative, Binary    |        -                   | Irrelevant |
# | balance         | Quantitative, Descrete | account balance            | Relevant   |
# | housing         | Qualitative, Binary    | housing or not             | Relevant   |
# | loan            | Qualitative, Binary    | loan or not                | Relevant   |
# | duration        | Quantitative, Descrete | duration of loan           | Relevant   |
# | campaign        | Qualitative, Binary    | from campaign or not       | Relevant   |
# | pdays           | Quantitative, Discrete | Days since last contact    | Relevant   |
# | previous        | Quantitative, Discrete | Number of prior contacts   | Relevant   |
# | poutfailure     | Qualitative, Binary    | Previous outcome = failure | Relevant   |
# | poutother       | Qualitative, Binary    | Previous outcome = other   | Relevant   |
# | con_cellular    | Qualitative, Binary    | Contact via cellular phone | Relevant   |
# | con_telephone   | Qualitative, Binary    | Contact via landline phone | Relevant   |
# | con_unknown     | Qualitative, Binary    | Contact type is unknown    | Irrelevant |
# | divorced        | Qualitative, Binary    | Divorced or not            | Relevant   |
# | married         | Qualitative, Binary    | did marriage or not        | Relevant   |
# | single          | Qualitative, Binary    | 1 for single               | Relevant   |
# | single          | Qualitative, Binary    | 1 for single               | Relevant   |
# | joadmin.        | Qualitative, Binary    | person is admin or not     | Relevant   |
# | joblue.collar   | Qualitative, Binary    | person blue collared ?     | Relevant   |
# | joentrepreneur  | Qualitative, Binary    | person is entrepre. ?      | Relevant   |
# | johousemaid     | Qualitative, Binary    | person is housemaid ?      | Relevant   |
# | jomanagement    | Qualitative, Binary    | person is management ?     | Relevant   |
# | joretired       | Qualitative, Binary    | person is retired ?        | Relevant   |
# | joretired       | Qualitative, Binary    | person is retired ?        | Relevant   |
# | joself.employed | Qualitative, Binary    | person is self employed ?  | Relevant   |
# | joservice       | Qualitative, Binary    | person is service man ?    | Relevant   |
# | jostudent       | Qualitative, Binary    | person is student ?        | Relevant   |
# | jounemployed    | Qualitative, Binary    | person is unemployed ?     | Relevant   |
# | jounknown       | Qualitative, Binary    | person is unknown ?        | Relevant   |
# | y               | Qualitative, Binary    | Client subscribed (yes/no) | Targert    |