# CS50's Introduction to Programming with Python - Final Project

**Topic:** Weather and Air Quality Tracker  
**Author:** Sadia Akter  
**Video Presentation:** https://youtu.be

## Project Overview

Completed in December 2026, this project is a command-line Python application built for Harvard's CS50's Introduction to Programming with Python (CS50P) course. It allows users to retrieve real-time weather conditions (temperature and wind speed) and air quality metrics (PM2.5 levels) for any city worldwide, receive actionable health advice, and compare environmental conditions between two cities side by side.

## Key Features & Architecture

*   **Live Meteorological & Air Quality Data:** Integrates with Open-Meteo's Geocoding, Weather Forecast, and Air Quality REST APIs using Python's `requests` library.
*   **Health Risk Evaluation:** Categorizes PM2.5 particulate matter levels (`Good`, `Moderate`, `Unhealthy for Sensitive Groups`, or `Unhealthy`) and provides clear safety recommendations.
*   **City-to-City Comparison:** Compares two different cities side by side to determine which location currently has cleaner air.
*   **Offline Resilience:** Includes built-in fallback data to handle network interruptions or API timeouts gracefully without crashing.
*   **Automated Unit Testing:** Verified using `pytest` (`test_project.py`) to ensure reliable data parsing, threshold evaluation, and error handling.

## How to Run

1. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the application:
   ```bash
   python project.py
   ```
3. Run unit tests:
   ```bash
   pytest test_project.py
b
