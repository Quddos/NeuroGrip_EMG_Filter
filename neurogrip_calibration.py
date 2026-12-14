
import serial
import csv
import time
from datetime import datetime

PORT = "COM9"
BAUD = 115200
DURATION = 10

filename = "neurogrip_calibration.csv"

ser = serial.Serial(PORT, BAUD, timeout=1)

# Allow Arduino to restart after serial connection
time.sleep(2)
ser.reset_input_buffer()

conditions = ["REST", "CONTRACTION", "RECOVERY"]

with open(filename, "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "timestamp",
        "condition",
        "filtered_emg",
        "envelope"
    ])

    for condition in conditions:

        input(
            f"\nPrepare for {condition}. "
            "Press ENTER when ready..."
        )

        print(f"Recording {condition} for 10 seconds...")

        ser.reset_input_buffer()
        start = time.time()

        count = 0

        while time.time() - start < DURATION:

            line = ser.readline().decode(
                "utf-8", errors="ignore"
            ).strip()

            if not line:
                continue

            try:
                values = line.split(",")

                if len(values) != 2:
                    continue

                filtered = float(values[0])
                envelope = float(values[1])

                timestamp = datetime.now().isoformat()

                writer.writerow([
                    timestamp,
                    condition,
                    filtered,
                    envelope
                ])

                count += 1

            except ValueError:
                continue

        file.flush()

        print(
            f"{condition} complete. "
            f"Captured {count} samples."
        )

ser.close()

print(f"\nCalibration saved to {filename}")
