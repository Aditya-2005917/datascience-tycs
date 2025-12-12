import numpy as np
import matplotlib.pyplot as plt
import panda as pd

ds = pd.read_csv("pract1.csv")

print("Data Head:\n",ds.head())

X = ds.iloc[:,:-1].values
Y = ds.iloc[:,3].values
print('\nInput:',X)
print('\nOutput:',Y)
