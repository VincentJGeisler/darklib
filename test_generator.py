#!/opt/anaconda3/envs/python312/bin/python3.12
"""Test script to verify generator logic."""

from darklibgen.generator import generate_sequence

times = [1, 2, 5, 10]
gains = [120, 200, 300]
temperature = -14

script = generate_sequence(times, gains, temperature)
print(script)
print("\n" + "="*50)
print(f"Generated {script.count('CREATE MASTER DARK')} capture blocks")
print(f"Expected: {len(times) * len(gains)} blocks")
