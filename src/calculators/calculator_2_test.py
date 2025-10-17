from typing import Any, List

from src.drivers.interfaces.driver_handler_interface import DriverHandlerInterface
from src.drivers.numpy_handler import NumpyHandler

from .calculator_2 import Calculator2


class FakeRequest:
    def __init__(self, body: Any) -> None:
        self.json = body


class FakeDriverHandler(DriverHandlerInterface):
    def standard_derivation(self, numbers: List[float]) -> float:
        return 3

    def variance(self):
        return 3


def test_calculate_integration():
    fake_request = FakeRequest({"numbers": [2.12, 4.62, 1.32]})
    calculator_2 = Calculator2(NumpyHandler())
    formatted_response = calculator_2.calculate(fake_request)
    print()
    print(formatted_response)
    assert isinstance(formatted_response, dict)
    assert formatted_response == {"data": {"Calculator": 2, "result": 0.08}}


def test_calculate():
    fake_request = FakeRequest({"numbers": [2.12, 4.62, 1.32]})
    calculator_2 = Calculator2(FakeDriverHandler())
    formatted_response = calculator_2.calculate(fake_request)
    print()
    print(formatted_response)
    assert isinstance(formatted_response, dict)
    assert formatted_response == {"data": {"Calculator": 2, "result": 0.33}}
