from typing import Any, List

from pytest import raises

from .calculator_3 import Calculator3


class FakeRequest:
    def __init__(self, body: Any) -> None:
        self.json = body


class FakeDriverHandlerError:
    def variance(self, numbers: List[float]):
        return 3


class FakeDriverHandler:
    def variance(self, numbers: List[float]):
        return 1_000_000


def test_calculate_with_variance_error():
    fake_request = FakeRequest({"numbers": [1, 2, 3, 4, 5]})
    calculator_3 = Calculator3(FakeDriverHandlerError())  # type: ignore
    with raises(Exception) as excinfo:
        calculator_3.calculate(fake_request)
    assert str(excinfo.value) == "Falha no processo: Variância menor que multiplicação"
    print()
    print(excinfo.value)


def test_calculate():
    fake_request = FakeRequest({"numbers": [1, 1, 1, 1, 100]})
    calculator_3 = Calculator3(FakeDriverHandler())  # type: ignore
    response = calculator_3.calculate(fake_request)
    assert response == {"data": {"Calculator": 3, "value": 1000000, "Success": True}}
    print()
    print(response)
