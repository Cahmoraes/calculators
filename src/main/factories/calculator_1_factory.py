from src.calculators.calculator_1 import Calculator1


class Calculator1_Factory:
    @staticmethod
    def create() -> Calculator1:
        return Calculator1()
