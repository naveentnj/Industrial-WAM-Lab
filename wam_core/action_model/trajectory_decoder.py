"""Decodes action sequence from latent plan"""
import torch
import torch.nn as nn

class TrajectoryDecoder(nn.Module):
    def __init__(self):
        super().__init__()
        # Implementation
