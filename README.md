# System Monitor

A Python script that monitors CPU, memory, and disk usage.

## How to run

pip install -r requirements.txt
python monitor.py

## What it does

- Checks CPU, memory and disk usage
- Prints a WARNING if any metric goes above 80%
- Runs automatically on every GitHub push via GitHub Actions
