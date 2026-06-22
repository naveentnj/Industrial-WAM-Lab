"""Language instruction conditioning module"""
import torch
import torch.nn as nn

class LanguageEncoder(nn.Module):
    def __init__(self):
        super().__init__()
        # Implementation
