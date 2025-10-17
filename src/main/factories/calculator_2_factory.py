from src.calculators.calculator_2 import Calculator2
from src.drivers.numpy_handler import NumpyHandler


class Calculator2_Factory:
    @staticmethod
    def create() -> Calculator2:
        numpy_handler = NumpyHandler()
        return Calculator2(numpy_handler)
