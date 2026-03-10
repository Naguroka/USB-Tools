# USBDetector & USBDiagnosis

Two lightweight Windows utilities designed to monitor, log, and diagnose USB device connections in real time using Windows Management Instrumentation (WMI).

## Features

- **USBDetector**: A continuous background monitor that logs specific timestamps and device identifiers whenever a USB device is plugged in or unplugged.
- **USBDiagnosis**: A deep scanning tool that retrieves extended metadata about connected USB devices, useful for troubleshooting driver issues.

## Tech Stack

- Python 3.8+
- `wmi` (Windows Management Instrumentation wrapper)
- `pywin32` (Windows API bindings)

## Prerequisites

- Windows Operating System
- Python 3.8 or higher
- Administrator Privileges (often required to poll WMI device states globally)

## Installation

1. Clone this repository:
```bash
git clone https://github.com/Naguroka/USB-Tools.git
```

2. Install dependencies:
```bash
pip install WMI pypiwin32
```

## Usage

**Run the continuous detector:**
```bash
python USBDetector/usb_detector.py
```
Output will be printed to the console and appended to a `usb_log.txt` file in the execution directory.

**Run the diagnostic tool:**
```bash
python USBDiagnosis/usb_diagnosis.py
```

## Project Structure

```
USB Tools/
  USBDetector/      # The monitoring tool
  USBDiagnosis/     # The detailed scanning tool
```
