# Biometric Access Auditor
A system that records and visualizes biometric authentication attempts.

## Overview
This project logs every biometric access attempt and generates analytical reports.  
It helps monitor system performance and detect suspicious authentication activity.

## Features
- Logs user access attempts (timestamp, score, result)  
- Generates visual reports with `matplotlib`
- CSV-based storage for audit trails  
- Easy integration with other biometric systems  

## Technologies Used
- **Python**
- **Pandas**
- **Matplotlib**
- **Datetime**

## Installation
```bash
pip install pandas matplotlib

## Usage
- Run main.py.
- The script logs access attempts and generates a bar chart report.
- Report is saved as data/report.png.

## Project Structure
biometric_access_auditor/
├── main.py
├── audit_manager.py
├── data/
│   ├── logs.csv
│   └── report.png
├── requirements.txt
└── README.md

## Scalability
- Can evolve into:
- Real-time biometric monitoring dashboards
- Cloud-based access analytics
- Integration with security event management systems
