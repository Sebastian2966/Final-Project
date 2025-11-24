#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Nov 17 10:57:13 2025

@author: Sebastian Herreid

"""

import numpy as np
import pandas as pd
from sklearn import linear_model


def readFile(fileName):
    data = pd.read_excel(fileName)
    return data
    
    

dataSet = readFile("projectTesting.xlsx")

#print(dataSet)
for col in dataSet:
    print(col)

print(len(col))

i = 0

vars = []

while i < len(col):
    vars.append(col)
    
    i = i + 1



salePrice = 0



    



    


