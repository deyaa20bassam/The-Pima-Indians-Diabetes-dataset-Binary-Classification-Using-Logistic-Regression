import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

train_df = pd.read_csv('diabetes_train.csv')
validation_df = pd.read_csv('diabetes_dev.csv')
test_df = pd.read_csv('diabetes_test.csv')

print(train_df.shape)
print(validation_df.shape)
print(test_df.shape)

print(train_df.columns)