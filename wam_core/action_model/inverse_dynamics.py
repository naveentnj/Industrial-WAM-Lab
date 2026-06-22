"""Infers actions needed to transition between consecutive video frames"""
import torch
import torch.nn as nn

class InverseDynamicsModel(nn.Module):
    def __init__(self):
        super().__init__()
        # Implementation
