
import serial
import socket
import time

# Arduino serial configuration
SERIAL_PORT = "COM9"
BAUD_RATE = 115200

# Unity UDP configuration
UNITY_IP = "127.0.0.1"
UNITY_PORT = 5005

# Create UDP sender
udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

print("Connecting to Arduino...")

ser = serial.Serial(
    SERIAL_PORT,
    BAUD_RATE,
    timeout=1
)

time.sleep(2)
ser.reset_input_buffer()

print("Arduino connected.")
print("Sending EMG data to Unity...")
print("Press CTRL+C to stop.")

try:
    while True:

        line = ser.readline().decode(
            "utf-8",
            errors="ignore"
        ).strip()

        if not line:
            continue

        values = line.split(",")

        if len(values) != 2:
            continue

        try:
            filtered = float(values[0])
            envelope = float(values[1])

            message = f"{filtered:.2f},{envelope:.2f}"

            udp.sendto(
                message.encode("utf-8"),
                (UNITY_IP, UNITY_PORT)
            )

            print(
                f"Filtered: {filtered:.2f} | "
                f"Envelope: {envelope:.2f}"
            )

        except ValueError:
            continue

except KeyboardInterrupt:
    print("\nStopping EMG bridge...")

finally:
    ser.close()
    udp.close()
    print("Connection closed.")
