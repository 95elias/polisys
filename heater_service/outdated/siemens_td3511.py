from heater_service.ir_head import IrHead
import logging


class SiemensTD3511:
    def __init__(self, ir_head: IrHead):
        self.head = ir_head
        self.recieve: int
        self.transmit: int
        self.dbg_idx = 0
        self.dgb_values = [
            1,
            1,
            1,
            1,
            1,
            -1,
            -1,
            -1,
            -1,
            -1,
            1,
            -1,
            1,
            1,
            -1,
            -1,
            -1,
            1,
            1,
            -1,
            1,
            1,
            -1,
            -1,
            0,
            0,
            1,
            0,
            1,
            0,
            1,
        ]

        # init sequence
        self.head.write("/?!\r\n")

        # there is an answer we don't know
        logging.info(f"Identification telegram: {self.head.read(8)}")

    def measure(self):
        # start sequence
        self.head.write("ACK050\r\n")

        # there is somethin coming back ?
        logging.info(f"Response with data: {self.head.read(20)}")

        self.recieve = 0
        self.transmit = 0
        if False:
            dbg_val = self.dgb_values[self.dbg_idx % len(self.dgb_values)]
            if dbg_val == 1:
                self.transmit = dbg_val * 4000
                self.recieve = 0

            if dbg_val == -1:
                self.recieve = dbg_val * -4000
                self.transmit = 0

            self.dbg_idx += 1
            logging.error(f"transmit {self.transmit}")
            logging.error(f"recieve {self.recieve}")
        return self.recieve, self.transmit

    def get_latest_measurement(self):
        return self.recieve, self.transmit


if __name__ == "__main__":
    siem = SiemensTD3511(IrHead())
