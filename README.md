# Moonlander

Moonlander is a lunar landing simulation where a reinforcement learning agent learns to control the engine throttle and make a safe landing.

## How it works

The simulator models vertical movement under lunar gravity. The agent reads three values: altitude, vertical velocity, and remaining fuel. It then chooses a throttle value between `0` and `1`.

Each episode starts with a random altitude, descent speed, mass, and maximum thrust. During flight, noise is added to the throttle and sensor readings so the agent has to handle changing conditions.

- **C++** handles movement, fuel use, and landing status.
- **pybind11** makes the C++ simulator available in Python.
- **Gymnasium** connects the simulator to the training algorithm.
- **PPO**, from Stable-Baselines3, learns the throttle policy using rewards.

The reward function is in `ai/reward.py`.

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

## Rewards

The reward function encourages downward progress and safe landings while charging for fuel and flight time:

| Event | Reward |
|---|---|
| Downward progress | +0.02 per metre |
| Fuel used | -0.02 per unit |
| Flight time | -0.02 per second |
| Safe landing | +100 |
| Crash | -100 minus 2 points per m/s of impact speed |
| Timeout | -200 |

These terms are added together each step. The simulator saves the impact velocity before setting the stopped lander's velocity to zero. A crash at 6 m/s costs 112 points, while a crash at 60 m/s costs 220 points, before other terms.

The original V2 and V2.1 checkpoints predate this fix. Their weights are unchanged. The correction affects crash rewards during evaluation and future training.
