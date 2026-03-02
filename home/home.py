import random
import time

class ElectricityMeter:
    def __init__(self):
        self.current = 0
        self.voltage = 0
        self.power = 0
        self.energy = 0
        self.tariff = 0.15 # $/kwh

    def simulate_readings(self):
        self.current = round(random.uniform(0, 10), 2) # A
        self.voltage = round(random.uniform(200, 250), 2) # V
        self.power = self.current * self.voltage # W
        self.energy += self.power / 3600 # wh

    def display_readings(self):
        print(f"current: {self.current:.2f} A")
        print(f"voltage: {self.voltage: .2f} V")
        print(f"power: {self.power: .2f} W")
        print(f"Energy: {self.energy: .2f} wh")
        print(f"cost: ${self.energy * self.tarrif / 1000: .2f}")

def main():
    meter = ElectricityMeter()
    while True:
        meter.simulate_readings()
        meter.display_readings()
        time.sleep(1)

if __name__ == "__main__":
    main()