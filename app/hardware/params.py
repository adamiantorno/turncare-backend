# Software Developed by and for Team Turncare of GENE 403/404 at the University of Waterloo 2023-2024

# BED CONFIG
V_CELLS = 4
H_CELLS = 4
NUM_CELLS = V_CELLS*H_CELLS

# Hardware Config
USB_PORT = "COM5"
COM_PORT = "/dev/ttyACM0"
COM_BAUD = 9800
BOARD_LAYOUT = {
    'digital': tuple(x for x in range(20)),
    'analog': (),
    'pwm': (3, 5, 6, 9, 10, 11),
    'use_ports': True,
    'disabled': (0, 1)  # Rx, Tx, Crystal
}
# Arduino Toggle Pins will match cell ID

# RPi Config
# Cell ID: [1, 2, 3, 4, 5, ...]
SENSOR_BOOTUP_DELAY = 0.05
RPI_GPIO_PINS = [
    4,
    5,
    6,
    12,
    13,
    16,
    17,
    18,
    19,
    20,
    21,
    22,
    23,
    24,
    25,
    26
]