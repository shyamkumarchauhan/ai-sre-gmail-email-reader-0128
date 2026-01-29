# AI-SRE Basic System Monitor

## Overview

This project implements a simple system resource monitor that tracks CPU and memory usage periodically. It logs the data and warns when usage exceeds defined thresholds, useful for basic system health monitoring.

## Architecture

- Python script reads system metrics at intervals.
- Logs info and warnings using standard logging.
- CLI arguments for interval and thresholds.

## Flow

graph TD;
  Start --> ReadMetrics[Read CPU & Memory Usage];
  ReadMetrics --> Log[Log Data & Warnings];
  Log --> Wait[Sleep Interval];
  Wait --> ReadMetrics;

## Usage

1. Install dependencies:

pip install psutil

2. Run the monitor:

python monitor.py --interval 5 --cpu-threshold 80 --mem-threshold 70

3. Check 'system.log' for output.

## References

- [psutil API](https://psutil.readthedocs.io/en/latest/)
- [Python logging](https://docs.python.org/3/library/logging.html)

