# Server Inventory CSV Report

## Project Overview
This Python project simulates a real-world cloud operations task where a server inventory CSV file is analyzed and summarized into a report.

The project demonstrates troubleshooting, CSV processing, file handling, logging, and basic automation scripting.

## Real-World Scenario
A cloud operations or platform engineering team maintains a CSV inventory of servers across production, development, and test environments. This script reads the inventory, counts servers by environment, identifies stopped servers, calculates total CPU allocation, and writes a summary report.

## Skills Demonstrated
- Python file handling
- CSV parsing with `csv.DictReader`
- Logging
- Error handling
- Debugging syntax, runtime, and logic errors
- Basic automation scripting
- Report generation
- Cloud operations-style inventory analysis

## Files
- `inventory_report_broken.py` — intentionally broken version used for debugging practice
- `inventory_report_fixed.py` — corrected working version
- `data/servers.csv` — sample server inventory data
- `reports/` — output report location

## How to Run
```bash
python inventory_report_fixed.py