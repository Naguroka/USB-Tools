import wmi
import logging
import time

# Configure logging
logging.basicConfig(
    filename='usb_log.txt',
    level=logging.INFO,
    format='%(asctime)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

def get_usb_devices():
    """Retrieve a list of connected USB devices with their names and IDs."""
    c = wmi.WMI()
    devices = {}
    for device in c.Win32_PnPEntity():
        if device.Caption and "USB" in device.Caption:  # Check if Caption exists before using it
            devices[device.DeviceID] = device.Caption
    return devices

def log_usb_event(action, device_name, device_id):
    """Log and print USB connect/disconnect events."""
    logging.info(f'USB {action}: {device_name} ({device_id})')
    print(f'USB {action}: {device_name} ({device_id})')

def monitor_usb():
    """Continuously monitor USB connections and disconnections."""
    print("Monitoring USB devices... Press Ctrl+C to stop.")
    known_devices = get_usb_devices()

    try:
        while True:
            time.sleep(2)  # Check every 2 seconds
            current_devices = get_usb_devices()

            # Detect new connections
            for device_id, device_name in current_devices.items():
                if device_id not in known_devices:
                    log_usb_event("Connected", device_name, device_id)

            # Detect disconnections
            for device_id, device_name in known_devices.items():
                if device_id not in current_devices:
                    log_usb_event("Disconnected", device_name, device_id)

            known_devices = current_devices  # Update known devices

    except KeyboardInterrupt:
        print("\nMonitoring stopped.")

if __name__ == "__main__":
    monitor_usb()