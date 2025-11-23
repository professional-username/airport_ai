"""
PCA implementation for feature selection.
TODO: Replace 'X' with actual group letter in filename and code.
"""

import hydra
from omegaconf import DictConfig
import pandas as pd
import numpy as np
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split

@hydra.main(version_base=None, config_path="../config", config_name="pca_config")
def main(cfg: DictConfig):
    print("PCA feature selection - Starting...")
    print(f"Configuration: {cfg}")
    
    # TODO: Load pre-processed data from features.csv
    # df = pd.read_csv(cfg.data.input_path)
    
    # TODO: Remove non-numeric columns and the target variable 'taxi time'
    # features = df.drop(columns=['taxi time', 'id', 'type', 'rwy'])
    # target = df['taxi time']
    
    # TODO: Split data into train (70%), validation (20%), test (10%)
    # using cfg.split.train_ratio, etc.
    
    # TODO: Standardize features using training set statistics
    # if cfg.pca.scale_features is True
    
    # TODO: Perform PCA on training set
    
    # TODO: Determine number of components to keep based on cfg.pca.variance_threshold
    
    # TODO: Transform all datasets using selected number of components
    
    # TODO: Save reduced datasets using cfg.data.train_output_path, etc.
    
    print("PCA feature selection - TODO: Implement remaining logic")
    print(f"Input path: {cfg.data.input_path}")
    print(f"Variance threshold: {cfg.pca.variance_threshold}")

if __name__ == '__main__':
    main()
