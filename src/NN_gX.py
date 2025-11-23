"""
Neural Network implementation for taxi time prediction.
TODO: Replace 'X' with actual group letter in filename and code.
"""

import pandas as pd
import numpy as np
import torch
import torch.nn as nn
import torch.optim as optim

class NeuralNetwork(nn.Module):
    def __init__(self, input_size, hidden_size, output_size=1):
        super(NeuralNetwork, self).__init__()
        # TODO: Define network architecture
        # Consider number of hidden layers and activation functions
        pass
        
    def forward(self, x):
        # TODO: Implement forward pass
        return x

def main():
    # TODO: Load reduced datasets
    # train_df = pd.read_csv('train_reduced_gX.csv')
    # val_df = pd.read_csv('validation_reduced_gX.csv')
    # test_df = pd.read_csv('test_reduced_gX.csv')
    
    # TODO: Separate features and target
    
    # TODO: Standardize features
    
    # TODO: Convert to PyTorch tensors
    
    # TODO: Determine model parameters
    # input_size = number of PCA components
    # hidden_size = choose appropriate number (explain reasoning in report)
    
    # TODO: Initialize model, loss function, optimizer
    
    # TODO: Training loop with validation
    
    # TODO: Evaluate on test set
    
    # TODO: Calculate metrics (RMSE, MAE, R²)
    
    # TODO: Visualize results (predicted vs actual, residuals)
    
    print("Neural Network implementation - TODO: Implement")
    print("Remember to use same train/val/test split as other models")
    print("Document choice of hidden layer nodes in report")

if __name__ == '__main__':
    main()
