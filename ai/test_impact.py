"""Run from the project root with python ai/test_impact.py."""
import os
import shutil
import unittest

if os.name == "nt" and shutil.which("g++"):
    dll_dir = os.add_dll_directory(os.path.dirname(shutil.which("g++")))

import numpy as np
import lander_cpp
from lander_env import LanderEnv


class ImpactTests(unittest.TestCase):
    def test_contact_reward(self):
        env = LanderEnv()
        for speed, expected in [(5, 100), (6, -112), (60, -220)]:
            with self.subTest(speed=speed):
                env.reset(seed=0)
                # No fuel means no thrust noise. In one second, gravity adds 1.62 m/s.
                # One metre of progress cancels the one-second time cost.
                env.rocket = lander_cpp.Lander(1, 1.62 - speed, 500, 3000, 0, 0, 2)
                self.assertEqual(env.rocket.get_impact_velocity(), 0)
                _, reward, terminated, truncated, _ = env.step(np.array([0.0]))
                self.assertTrue(terminated)
                self.assertFalse(truncated)
                self.assertEqual(env.crashed, speed > 5)
                self.assertAlmostEqual(reward, expected)
                self.assertEqual(env.rocket.get_velocity(), 0)
                self.assertAlmostEqual(env.rocket.get_impact_velocity(), -speed)
        env.close()


if __name__ == "__main__":
    unittest.main()
