from src.logger import logger

class Machine:
    def __init__(self, name, os, cpu, ram):
        self.name = name
        self.os = os
        self.cpu = cpu
        self.ram = ram

        logger.info(f"Machine object created: {self.name}, {self.os}, {self.cpu} CPU, {self.ram} GB RAM")

    def to_dict(self):
        return {
            "name": self.name,
            "os": self.os,
            "cpu": self.cpu,
            "ram": self.ram
        }

    def __str__(self):
        return f"{self.name} ({self.os}) - {self.cpu} CPU / {self.ram} GB RAM"
