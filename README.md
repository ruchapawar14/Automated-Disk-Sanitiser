# Automated Disk Sanitiser

## Overview

Automated Disk Sanitiser is a Python-based automation tool that detects and removes duplicate files using MD5 checksum comparison. The application automatically generates log reports, sends them via email, and supports scheduled execution for periodic disk cleanup.

---

## Features

- Detects duplicate files using MD5 checksum
- Automatically removes duplicate files while retaining one original copy
- Generates timestamp-based log reports
- Sends log reports via email
- Supports scheduled execution
- Command-line interface
- Directory validation and error handling

---

## Technologies Used

- Python 3
- Hashlib (MD5)
- OS Module
- Schedule
- SMTP
- SSL

---

## Project Structure

```text
Automated-Disk-Sanitiser/
│
├── AutomatedDiskSanitiser.py
├── Demo/
├── LogFiles/
├── README.md
└── .gitignore
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/Automated-Disk-Sanitiser.git
```

Navigate to the project directory:

```bash
cd Automated-Disk-Sanitiser
```

Install the required package:

```bash
pip install schedule
```

---

## Configuration

Before running the application, open **AutomatedDiskSanitiser.py** and configure your Gmail credentials:

```python
sender_email = "your_email@gmail.com"
app_password = "your_gmail_app_password"
```

> **Note:** Use a Gmail **App Password** instead of your Gmail account password.

---

## How to Run

### Display Help

```bash
python AutomatedDiskSanitiser.py --h
```

### Display Usage

```bash
python AutomatedDiskSanitiser.py --u
```

### Run the Application

```bash
python AutomatedDiskSanitiser.py 30 Demo LogFiles receiver@gmail.com
```

### Command-Line Arguments

| Argument | Description |
|----------|-------------|
| `30` | Time interval in seconds |
| `Demo` | Directory to scan for duplicate files |
| `LogFiles` | Directory where log files will be stored |
| `receiver@gmail.com` | Email address to receive the log report |

---

## Output

The application performs the following tasks:

- Scans the specified directory.
- Detects duplicate files using MD5 checksum.
- Deletes duplicate files while retaining one original copy.
- Generates a log report.
- Sends the log report as an email attachment.
- Repeats the process at the specified time interval.

---

## Example

```bash
python AutomatedDiskSanitiser.py 30 Demo LogFiles example@gmail.com
```

---

## Author

**Rucha Hanumant Pawar**

---

## License

This project is developed for educational purposes.
