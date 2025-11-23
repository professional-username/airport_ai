"""
PCA implementation for feature selection.
TODO: Replace 'X' with actual group letter in filename and code.
"""

import pandas as pd
import numpy as np
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split

def main():
    # TODO: Load pre-processed data from features.csv
    # df = pd.read_csv('features.csv')
    
    # TODO: Remove non-numeric columns and the target variable 'taxi time'
    # features = df.drop(columns=['taxi time', 'id', 'type', 'rwy'])
    # target = df['taxi time']
    
    # TODO: Split data into train (70%), validation (20%), test (10%)
    
    # TODO: Standardize features using training set statistics
    
    # TODO: Perform PCA on training set
    
    # TODO: Determine number of components to keep (e.g., 95% variance)
    
    # TODO: Transform all datasets using selected number of components
    
    # TODO: Save reduced datasets
    # train_reduced_df.to_csv('train_reduced_gX.csv', index=False)
    # val_reduced_df.to_csv('validation_reduced_gX.csv', index=False)
    # test_reduced_df.to_csv('test_reduced_gX.csv', index=False)
    
    print("PCA feature selection - TODO: Implement")
    print("Remember to perform PCA only on training set!")
    print("Save reduced datasets with appropriate names")

if __name__ == '__main__':
    main()
