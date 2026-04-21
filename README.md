# Black-Box Prompt Search via SPSA-inspired Optimization

A lightweight framework for exploring how small prompt perturbations 
affect LLM behavior — without access to model gradients.

## Motivation

White-box adversarial attacks (e.g. GCG) require access to model gradients. 
In practice, most LLMs are black-box APIs. This project applies ideas from 
**Simultaneous Perturbation Stochastic Approximation (SPSA)** — a gradient-free 
optimization method — to search for prompt modifications that shift model behavior.

This connects classical stochastic optimization (Robbins-Monro, SPSA) with 
modern LLM robustness research.

## How It Works

1. Start with a base prompt
2. Randomly perturb it (add/modify words)
3. Query the model and score the response
4. Keep perturbations that increase the score
5. Repeat until target behavior is found

## Results

The algorithm finds behavior-shifting prompts in under 20 iterations 
using only input-output access to the model.

![Score over iterations](results/scores.png)

## Related Work

This project is inspired by:
- Spall (1992) — SPSA algorithm
- Sergeenko et al. (2022) — Accelerated SPSA for tracking under 
  unknown-but-bounded disturbances (ACC 2022)
- Zou et al. (2023) — Universal and Transferable Adversarial Attacks on LLMs (GCG)

## Setup

```bash
pip install anthropic python-dotenv matplotlib
cp .env.example .env  # add your ANTHROPIC_API_KEY
```

## Usage

```bash
cd src
python evaluate.py
```

## Structure

```
jailbreak-spsa/
├── src/
│   ├── api_client.py   # Claude API wrapper
│   ├── optimizer.py    # SPSA-inspired search
│   └── evaluate.py     # Results + visualization
├── results/
│   ├── results.csv
│   └── scores.png
└── README.md
```