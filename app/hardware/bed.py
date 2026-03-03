# Software Developed by and for Team Turncare of GENE 403/404 at the University of Waterloo 2023-2024

import board
import time

import RPi.GPIO as GPIO
from pyfirmata2 import Board
from adafruit_dps310.basic import DPS310

from . import params
# import params

# Setup Board to use Analog Pins as Digital
class Turncare_Arduino(Board):
    def __init__(self, *args, **kwargs):
        args = list(args)
        args.append(params.BOARD_LAYOUT)
        super(Turncare_Arduino, self).__init__(*args, **kwargs)

    def __str__(self):
        return "Arduino {0.name} on {0.sp.port}".format(self)


class Cell():
    def __init__(self, pk) -> None:
        self.id = pk
        self.curr_p = 0
        self.target_p = 0
        self.valve_state = 0
        self.valve_pin = pk+1
        self.sensor_pin = params.RPI_GPIO_PINS[pk-1]
        GPIO.setup(self.sensor_pin, GPIO.OUT)
        GPIO.output(self.sensor_pin, GPIO.LOW)
    
    def __str__(self) -> str:
        s = f"Cell {self.id}:  (Arduino Pin: {self.valve_pin})  (RPi Pin: {self.sensor_pin}) \n"
        s += f"Current Pressure: {self.curr_p} \t Target Pressure: {self.target_p} \t Valve State: {self.valve_state} \n \n"
        return s
    

class Bed():
    def __init__(self) -> None:
        print("Connecting to Arduino...")
        self.ser = Turncare_Arduino(params.COM_PORT)
        self.i2c = board.I2C()
        self.cells = self.create_bed()
    
    def __str__(self) -> str:
        s = ""
        for cell in self.cells: s += cell.__str__()
        return s
    
    def create_bed(self):
        cells = []
        for cell_id in range(1, params.NUM_CELLS+1):
            cell = Cell(cell_id)
            cells.append(cell)
        return cells
        
    def open_valve(self, cell_id):
        idx = cell_id - 1
        valve_pin = self.cells[idx].valve_pin
        self.cells[idx].valve_state = 1
        self.ser.digital[valve_pin].write(1)

    def close_valve(self, cell_id):
        idx = cell_id - 1
        valve_pin = self.cells[idx].valve_pin
        self.cells[idx].valve_state = 0
        self.ser.digital[valve_pin].write(0)
    
    def toggle_valve(self, cell_id):
        idx = cell_id - 1
        valve_pin = self.cells[idx].valve_pin
        curr_state = self.cells[idx].valve_state
        new_state = 0 if curr_state else 1
        self.cells[idx].valve_state = new_state
        self.ser.digital[valve_pin].write(new_state)
        return new_state

    def read_pressure(self, cell_id):
        # Save Indexing
        idx = cell_id - 1   
        sensor_pin = self.cells[idx].sensor_pin
        # Turn on Sensor and Read Pressure
        GPIO.output(sensor_pin, GPIO.HIGH)
        time.sleep(params.SENSOR_BOOTUP_DELAY)
        dps = DPS310(self.i2c)
        self.cells[idx].curr_p = dps.pressure
        print(self.cells[idx])
        # Turn off
        GPIO.output(sensor_pin, GPIO.LOW)

    def shutdown(self):
        print("Shutting Down...")
        GPIO.cleanup() # reset all rpi switches
        for cell in self.cells:
            # close all valves
            valve_pin = cell.valve_pin
            self.ser.digital[valve_pin].write(0)
    



        