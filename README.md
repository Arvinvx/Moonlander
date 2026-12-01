# Moonlander

A lunar lander simulation with a reinforcement learning agent that learns to control the engine throttle.

I'm building this project to learn how C++ physics, Python, and reinforcement learning work together. It is still in development, and I am experimenting with the reward function and training settings.

**Lander V2.1 is the best model currently available for this project and the recommended version to use.** Lander V1 is old, is no longer recommended, and has been removed from the current files.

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
│   ├── train.py                # PPO training
│   ├── eval.py                 # Model evaluation
│   ├── lander_env.py           # Gymnasium environment
│   ├── reward.py               # Reward rules
│   └── lander_cpp.pyd          # Compiled Windows extension
├── cpp/
│   ├── Lander.h                # Simulator interface
│   ├── Lander.cpp              # Physics and landing logic
│   ├── bindings.cpp            # Python bindings
│   └── main.cpp                # Standalone C++ example
├── model/
│   ├── lander-v2.zip           # Earlier checkpoint used for further training
│   └── lander-v2.1             # Recommended checkpoint (ZIP archive without .zip)
├── experiments/
│   └── legacy_mlp_agent.py     # Early MLP experiment
├── assets/
│   └── image.png
├── .gitignore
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
| Crash | -100, plus an intended speed penalty |
| Timeout | -200 |

These terms are added together each step. The intended crash penalty includes `-2 × abs(velocity)`, but the C++ simulator resets velocity to zero on ground contact before Python reads it. This means the extra speed penalty currently adds nothing.
