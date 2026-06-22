# Industrial-WAM-Lab

Welcome to the **Industrial-WAM-Lab**, a comprehensive research and implementation repository demonstrating **World Action Models (WAMs)** for industrial robotics. This repository serves as an educational, modular, and production-inspired foundation comparing WAMs with Vision-Language-Action (VLA) architectures and implementing predictive physical reasoning.

## Project Vision

At the core of this repository is the implementation of a World Action Model architecture, formulated as:

`p(o', a | o, l)`

Where:
- `o`  = current observation
- `l`  = language instruction
- `o'` = predicted future observation
- `a`  = robot action trajectory

The model is designed to:
- Predict future video states.
- Predict robot actions jointly.
- Learn implicit physics, including collision, friction, object motion, contact dynamics, and force interactions.
- Support cross-embodiment learning from videos.
- Support simulation and real robot deployment.

---

## Primary Use Cases

### A. Electronics Manufacturing
- PCB assembly
- Pick and place
- Screw insertion
- Connector insertion
- Testing and inspection

### B. Automotive and EV Manufacturing
- Battery module assembly
- Battery inspection
- E-motor assembly
- Powertrain assembly
- Welding assistance
- Sealant dispensing

### C. Hazardous Inspection
- Nuclear facilities
- Chemical plants
- Oil and gas platforms
- Fire and disaster response
- Confined spaces

---

## Supported Robots

### 1. Industrial Arms
- Universal Robots UR5
- Franka Panda
- FANUC-style manipulators
- KUKA manipulators

### 2. Multi-finger Hands
- Allegro Hand
- Inspire Hand
- Shadow Hand

### 3. Quadrupeds
- Unitree Go2 & B2
- ANYmal
- CHAMP framework robots (integrated via [chvmp/champ](https://github.com/chvmp/champ) and [chvmp/robots](https://github.com/chvmp/robots))

---

## Architecture Diagrams

### 1. WAM Working Pipeline

```mermaid
graph TD
    A1(Camera) --> E(Multi-modal Encoders)
    A2(Language) --> E
    A3(Proprioception) --> E
    
    E --> V(Video Tokenization)
    V --> J(Joint Video-Action Diffusion Transformer)
    
    J --> P1(Predict Future Frames)
    J --> P2(Predict Action Trajectory)
    
    P1 --> M(Model Predictive Control)
    P2 --> M
    
    M --> R(Robot Controller)
    R --> F(Environment Feedback)
    F --> A1
    F --> A3
    
    style E fill:#e1f5fe,stroke:#01579b
    style V fill:#e1f5fe,stroke:#01579b
    style J fill:#f3e5f5,stroke:#4a148c
    style M fill:#fff3e0,stroke:#e65100
    style R fill:#e8f5e9,stroke:#1b5e20
```

### 2. VLA vs WAM Comparison

```mermaid
graph LR
    subgraph Vision-Language-Action (VLA)
        O1[Observation] --> VLA_Node(Direct Action Policy)
        L1[Language] --> VLA_Node
        VLA_Node --> A1[Action]
    end
    
    subgraph World Action Model (WAM)
        O2[Observation] --> WAM_Node(Future Prediction)
        L2[Language] --> WAM_Node
        WAM_Node --> P[Physics Understanding]
        P --> TP[Trajectory Planning]
        TP --> A2[Action]
    end

    style VLA_Node fill:#ffebee,stroke:#b71c1c
    style WAM_Node fill:#e8eaf6,stroke:#1a237e
    style P fill:#e8eaf6,stroke:#1a237e
    style TP fill:#e8eaf6,stroke:#1a237e
```

---

## Repository Structure Overview

```text
Industrial-WAM-Lab/
├── docs/                # Theory and concept explanations
├── diagrams/            # Architecture and pipeline diagrams
├── datasets/            # Datasets for various domains
├── wam_core/            # Core World Action Model logic (Encoders, DiT, planners)
├── robotics/            # Embodiment-specific adapters and controllers
├── simulation/          # Support for Isaac Lab, MuJoCo, Genesis, and Gazebo
├── examples/            # Runnable scripts for various use cases
├── benchmarks/          # Testing WAMs vs VLAs and Sim2Real gap
├── notebooks/           # Educational Jupyter Notebooks
├── deployment/          # ROS2, Docker, Inference servers
└── assets/              # Gifs, videos, and figures
```

---

## Research Context

This repository is heavily inspired by recent breakthroughs in embodied AI. Below is a summary of the two foundational papers guiding our work:

### 1. World Action Models: The Next Frontier in Embodied AI
**Source:** [arXiv:2605.12090](https://arxiv.org/abs/2605.12090)

**Summary:** 
While Vision-Language-Action (VLA) models have shown strong semantic generalization, they typically map observations directly to actions without understanding how the physical world evolves under those interventions. This paper formally defines **World Action Models (WAMs)** as the emerging paradigm that unifies predictive state modeling (World Models) with action generation. Rather than just predicting what to do, WAMs target a joint distribution over future states and actions. The paper taxonomizes WAMs into Cascaded and Joint approaches, analyzing their performance across various evaluation protocols emphasizing visual fidelity, physical commonsense, and action plausibility. This shift represents a critical step toward robots that possess intuitive physical reasoning.

### 2. Do World Action Models Generalize Better than VLAs? A Robustness Study
**Source:** [arXiv:2603.22078](https://arxiv.org/abs/2603.22078)

**Summary:** 
This empirical study directly compares state-of-the-art VLAs against newly released WAMs across benchmarks like LIBERO-Plus and RoboTwin 2.0-Plus. The findings highlight that WAMs exhibit substantially greater robustness to visual and language perturbations. Because WAMs are often pretrained on massive corpora of web video, they internalize rich spatiotemporal priors. When adapting these models for robotics, this "explicit dynamic prediction capacity" allows them to handle unseen scenarios much better than VLAs. For instance, while some top-tier VLAs achieve decent robustness through immense multi-domain robotic datasets, WAMs efficiently leverage passive video data to bootstrap their understanding of physical interactions.

---

## Getting Started

*(Installation and usage instructions will be added in upcoming releases.)*

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
