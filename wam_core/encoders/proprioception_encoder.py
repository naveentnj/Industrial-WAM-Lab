"""Robot state encoder (joint positions, velocities, forces)"""
import torch
import torch.nn as nn

class ProprioceptionEncoder(nn.Module):
    def __init__(self):
        super().__init__()
        # Implementation
