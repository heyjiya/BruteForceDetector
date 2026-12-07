# Brute Force Attack Detection System

A Python-based cybersecurity project that analyzes login records, tracks failed and successful login attempts, and identifies suspicious IP addresses that may indicate a brute force attack.

## Features

- Reads login records from a text file.
- Tracks failed and successful login attempts.
- Counts failed attempts for each IP address.
- Detects suspicious activity using a predefined threshold.
- Generates a security report with a timestamp.
- Handles missing files and invalid log records.

## Technologies Used

- **Python** – Main programming language
- **File Handling** – Reads login records from a text file
- **Collections (defaultdict)** – Counts login attempts by IP address
- **Datetime** – Generates the report timestamp
- **Pathlib** – Locates the log file

## Project Structure

```text
BruteForceDetector/
│
├── brute_force_detector.py
├── login_logs.txt
└── README.md
```

## How It Works

1. The program reads login records from `login_logs.txt`.
2. It identifies the IP address and login status.
3. It counts failed and successful login attempts for each IP.
4. If an IP address has 5 or more failed attempts, the system generates a security alert.
5. Finally, it displays a security report.

## How to Run

1. Install Python on your computer.
2. Download or clone this repository.
3. Keep both Python and log files in the same folder.
4. Open the terminal in that folder.
5. Run the following command:

```bash
python brute_force_detector.py
```

## Sample Detection Rule

**Threshold:** 5 failed login attempts.

If an IP address has 5 or more failed attempts, the system displays:

`ALERT! Suspicious Activity Detected`

## Project Files

- `brute_force_detector.py` – Main Python detection program.
- `login_logs.txt` – Sample login activity records.
- `README.md` – Project documentation.

## Disclaimer

This project uses simulated login records for educational purposes. It analyzes the complete log file and does not perform real-time monitoring.

## Author
Jiya Kumari 

## Project Output

Here is a screenshot of the program running and detecting suspicious login activity.

![Brute Force Detection Output](brute-force-output.png)

Developed as a Python Cybersecurity Learning Project.
