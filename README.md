# 🖥️ System Health Monitor

A Python-based CLI tool that monitors CPU, RAM, disk, and network usage in real time on macOS.

## Features
- Live terminal dashboard that refreshes every 5 seconds
- Logs all readings to a CSV file with timestamps
- Detects anomalies and sends native Mac desktop notifications when CPU > 85% or RAM > 80%

## Tech Stack
Python, psutil, csv, datetime, osascript

## How to Run

### Install dependencies
pip3 install psutil schedule

### Run the monitor
python3 monitor.py

Press Ctrl+C to stop. Logs are saved to health_log.csv.

## What I Learned
- How to interface with OS-level hardware metrics using psutil
- CSV file I/O and data logging in Python
- Threshold-based anomaly detection logic
- Sending native macOS notifications via osascript
