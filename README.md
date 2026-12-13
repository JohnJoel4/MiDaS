---
title: MiDaS
emoji: 📐
colorFrom: blue
colorTo: indigo
sdk: gradio
app_file: app.py
pinned: false
---

# MiDaS

[![Open in Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/JohnJoel4/MiDaS/blob/main/notebooks/experiment.ipynb)

## Overview

Predicts relative depth from a single RGB image and visualizes nearer versus farther regions.

- **Task:** Monocular depth estimation
- **Pretrained checkpoint:** `Intel/dpt-hybrid-midas`
- **Training:** No training or fine-tuning; inference with pretrained weights.
- **Notebook:** [Open the experiment in Google Colab](https://colab.research.google.com/github/JohnJoel4/MiDaS/blob/main/notebooks/experiment.ipynb)

## Repository structure

```text
MiDaS/
├── app.py
├── requirements.txt
└── notebooks/
    └── experiment.ipynb
```

## Run the notebook

1. Open the Colab badge above.
2. Select a GPU runtime when recommended.
3. Run cells from top to bottom.
4. Try different inputs and record output quality, limitations, and runtime.

## Run the interactive demo locally

```bash
python -m venv .venv
pip install -r requirements.txt
python app.py
```

The Gradio app entry point is prepared for a Hugging Face Gradio Space. A live Space URL will be added after the Space is created and deployment succeeds; no live URL is claimed yet.

## Experiments and evaluation

This is an inference-focused learning experiment with a reproducible smoke test. Run a larger representative test set and document the hardware and evaluation method before treating results as a benchmark.

## Limitations

This is relative monocular depth, not metric distance in metres. Scale and quality vary with scene and camera.

## Model source

The checkpoint is loaded from its upstream model repository at runtime. Review its model card, terms, and license before redistribution or commercial use.

## Scope

This educational project demonstrates loading and using a pretrained model. It does not claim universal accuracy or suitability for high-stakes decisions.
