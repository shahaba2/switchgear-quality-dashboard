# Switchgear Quality Dashboard

A manufacturing quality monitoring prototype developed
by Shahab Ahmad Shahidi, an Electrical Engineering
student at Virginia Commonwealth University.

## Overview

Inspired by my experience in switchgear and panelboard
assembly at Anord-Mardix, this project demonstrates how
software and embedded hardware can support manufacturing
quality monitoring and Lean process improvement.

## Features

- First-pass yield and overall inspection yield
- Inspection and retest tracking
- Defect Pareto analysis
- Rework and recovered-unit monitoring
- CSV-based inspection history
- USB-powered Arduino PASS/FAIL inspection station
- LED indicators and software button debouncing

## Technologies

- Python
- Streamlit
- Pandas
- Altair
- PySerial
- Arduino UNO R3
- C/C++

## Validation

The initial simulated dataset contains six fictional units.
Four passed their first inspection, producing a first-pass
yield of 66.7%. Missing label was the most frequent defect.

A successful retest was recorded without overwriting the
original failed inspection or changing first-pass yield.

Physical PASS and FAIL buttons were also successfully
tested through USB communication and CSV logging.

## Running Locally

Install the dependencies:

    py -m pip install streamlit pandas altair pyserial

Launch the dashboard:

    py -m streamlit run app.py

The dashboard also supports manual inspection logging
without an Arduino connected.

## Disclaimer

This is an independent educational prototype using
entirely simulated inspection data. It does not use
confidential company records or procedures, perform
actual switchgear testing, or constitute a
production-ready quality management system.