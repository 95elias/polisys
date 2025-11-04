import serial
import serial.tools.list_ports
import logging

class IrHead:
    def __init__(self):
        # get all comports and check if the required one is there
        comports = serial.tools.list_ports.comports()
        for port in comports:
            if "CP2102 USB to UART Bridge Controller" in str(port):
                logging.info(f"Found IR head at {port.device}")
                self.port = port
                break
        else:
            raise RuntimeError("Ir head was not detected - is it attached?")
        
        # open serial connection
        self.serial = serial.Serial(self.port.device, baudrate=9600, timeout=1)

    def read(self, n_bytes) -> str:
        return self.serial.read(n_bytes).decode(errors="ignore")

    def write(self, data: str):
        self.serial.write(data.encode())


if __name__ == "__main__":
    head = IrHead()

    while True:
        head.write("hello head")
        print(head.read(len("hello head")))


