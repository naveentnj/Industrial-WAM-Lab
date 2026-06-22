"""Predicts p(o' | o, a, l)"""
import torch
import torch.nn as nn

class FuturePredictor(nn.Module):
    def __init__(self):
        super().__init__()
        # Implementation
