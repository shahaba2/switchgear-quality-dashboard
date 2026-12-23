
# Switchgear Quality Dashboard

An independent manufacturing quality monitoring prototype developed by Shahab Ahmad Shahidi, an Electrical Engineering student at Virginia Commonwealth University.

## Overview

Inspired by my experience in switchgear and panelboard assembly at Anord-Mardix, this project demonstrates how software and embedded hardware can support manufacturing quality monitoring and Lean process improvement.

## Dashboard

![Quality Dashboard](docs/quality-dashboard.png)

## Features

- First-pass yield and overall inspection yield
- Inspection and retest tracking
- Defect Pareto analysis
- Rework and recovered-unit monitoring
- CSV-based inspection history
- USB-powered Arduino PASS/FAIL inspection station
- LED indicators and software button debouncing
- Manual inspection logging without hardware

## Hardware Prototype

| PASS Indicator | FAIL Indicator |
|---|---|
| ![PASS](docs/pass-station.jpeg) | ![FAIL](docs/fail-station.jpeg) |

The inspection station uses an Arduino UNO R3, two push buttons, red and green LEDs, 220-ohm resistors, and USB serial communication.

[View hardware demonstration video](docs/hardware-demo.mp4)

## System Architecture

    PASS/FAIL Buttons
           |
       Arduino UNO R3
           |
    USB Serial Communication
           |
       Python / PySerial
           |
      CSV Inspection Log
           |
     Streamlit Dashboard

## Technologies

- Python
- Streamlit
- Pandas
- Altair
- PySerial
- Arduino UNO R3
- C/C++

## Validation

The initial validation dataset consisted of six fictional units.
Four passed their first inspection, producing a first-pass
yield of 66.7%. Missing label was the most frequent defect.

A successful retest was recorded without overwriting the
original failure or changing first-pass yield.

The included CSV also contains subsequent simulated test entries.

Physical PASS and FAIL buttons were successfully tested through
USB communication and CSV logging.

![Inspection and Retest History](docs/inspection-retest-history.png)

## Manufacturing Applications

This prototype explores how digital inspection tracking could help:

- Identify recurring assembly defects.
- Prioritize improvement opportunities through Pareto analysis.
- Monitor first-pass yield and rework.
- Preserve inspection history and traceability.

## Running Locally

Install dependencies:

    py -m pip install -r requirements.txt

Launch the dashboard:

    py -m streamlit run app.py

The dashboard supports manual inspection logging without
an Arduino connected.

## Disclaimer

This is an independent educational prototype using entirely
simulated inspection data. It does not use confidential company
records or procedures, perform actual switchgear testing, or
constitute a production-ready quality management system.

No actual manufacturing performance improvements are claimed.

## Author

Shahab Ahmad Shahidi  
B.S. Electrical Engineering — Virginia Commonwealth University
