# Hardware HashSet Visualizer

## Overview
A Python-based Hardware HashSet Visualization tool that demonstrates how hashing and collision handling work using an interactive graphical interface.

## Features
- Hash-based indexing using ASCII values.
- Hash function using multiplication by 31.
- Modulo operation to determine array slots.
- Collision handling using separate chaining.
- Duplicate detection to prevent duplicate entries.
- Interactive memory visualization using Tkinter and Matplotlib.

## Technologies Used
- Python
- Tkinter
- Matplotlib

## Hashing Logic
1. Calculate the ASCII sum of the input string.
2. Multiply the sum by 31 to generate a hash code.
3. Apply modulo 8 to determine the array index.
4. Store the element in the corresponding slot.
5. Check for duplicates before insertion.

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

## Project Purpose
To demonstrate hashing, hash table indexing, collision handling, and duplicate detection through an interactive visualization.