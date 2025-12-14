import time

import serial
import serial.tools.list_ports

class SerialArduino:
    def __init__(self, begin = "#", end="*", separator=";"):
        ports = list(serial.tools.list_ports.comports())
        self.port = ""
        for port in ports:
            if ("Arduino" in port.manufacturer):
                self.port = port.device
        if (port==""):
            raise Exception("Couldnt find arduino, make sure it s conected")
        self.begin = begin
        self.separator = separator
        self.end = end
        self.ser = serial.Serial(self.port, 9600)
        time.sleep(2)

    def send(self, data):
        data = self.begin + self.separator.join([str(i) for i in data]) + self.end
        self.ser.write(f"{data}\n".encode('utf-8'))
