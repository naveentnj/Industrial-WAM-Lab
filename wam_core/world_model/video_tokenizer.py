"""Tokenizes video streams into discrete or continuous latents"""
import torch
import torch.nn as nn

class VideoTokenizer(nn.Module):
    def __init__(self):
        super().__init__()
        # Implementation
