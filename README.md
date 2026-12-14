# MiDaS

[**View Experiment Gist**](https://gist.github.com/JohnJoel4/d76926b5520560a262111784a9bcb0a2)

[![Open in Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/JohnJoel4/MiDaS/blob/main/notebooks/MiDaS_Experiment.ipynb)

## Overview

Predicts relative depth from a single RGB image and visualizes nearer versus farther regions.

- **Task:** Monocular depth estimation
- **Pretrained checkpoint:** `Intel/dpt-hybrid-midas`
- **Training:** This project uses existing pretrained weights for inference. It does not train or fine-tune the model.
- **Experiment notebook:** [Open in Google Colab](https://colab.research.google.com/github/JohnJoel4/MiDaS/blob/main/notebooks/MiDaS_Experiment.ipynb)

## Run the experiment

1. Open the Colab badge above.
2. Connect to your own Colab runtime. Select a GPU runtime when recommended and available.
3. Run the notebook cells from top to bottom.
4. Try additional inputs and prompts, then record the outputs and observations.

## What to investigate

- What does the model predict or generate?
- How does its output change across different inputs?
- How long does inference take in your runtime?
- What are its failure cases and practical limitations?

## Limitations

This is relative monocular depth, not metric distance in metres. Scale and quality vary with scene and camera.

## Model source

The notebook downloads the pretrained checkpoint from its upstream model repository when needed. Review the model card, license, and terms before redistribution or commercial use.

## Project status

The notebook and inference workflow are published for experimentation. Runtime results and evaluation findings will be added after the notebook has been executed and its outputs have been checked.
