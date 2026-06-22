"""Vision Encoders for processing current and future visual states"""
import torch
import torch.nn as nn

class VisionEncoder(nn.Module):
    def __init__(self):
        super().__init__()
        # Implementation
