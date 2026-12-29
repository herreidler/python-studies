"""Classify a randomly generated age into a life stage."""

import random

age = random.randint(1, 80)

if age < 12:
    print(f"You are a child and you are {age} years old.")
elif age < 20:
    print(f"You are a teenager and you are {age} years old.")
elif age < 65:
    print(f"You are an adult and you are {age} years old")
else:
    print(f"You are a senior citizen and you are {age} years old.")
