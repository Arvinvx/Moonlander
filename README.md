# Moonlander

Moonlander is a lunar landing simulation where a reinforcement learning agent learns to control the lander's engine throttle and make a safe landing.

## How it works

The C++ simulator models the lander's vertical movement, fuel use, and landing. Python connects the simulator to Gymnasium, and a PPO agent from Stable-Baselines3 learns a throttle policy. The agent observes altitude, vertical speed, and fuel, then chooses a throttle from 0 to 1. **pybind11** connects the C++ simulator to Python.

## Project structure

```text
.
├── ai/
│   ├── train.py
│   ├── eval.py
│   ├── lander_env.py
│   ├── reward.py
│   └── lander_cpp.pyd
├── cpp/
│   ├── Lander.h
│   ├── Lander.cpp
│   ├── bindings.cpp
│   └── main.cpp
├── model/
│   ├── lander-v2.zip
│   └── lander-v2.1
├── experiments/
│   └── legacy_mlp_agent.py
├── assets/
│   └── image.png
└── README.md
```

## Reward

The reward guides the agent toward a safe, fuel-efficient landing:

- **+100** for a safe landing
- **−100** for a crash
- **−200** for running out of time
- Small rewards for descending, and small penalties for fuel use and flight time

