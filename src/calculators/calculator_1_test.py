from typing import Any
from pytest import raises
from .calculator_1 import Calculator1


class FakeRequest:
    def __init__(
        self,
        body: Any,
    ) -> None:
        self.json = body


def test_calculate():
    fake_request = FakeRequest(body={"number": 1})
    calculator_1 = Calculator1()
    response = calculator_1.calculate(fake_request)
    # Formato da Resposta
    assert "data" in response
    assert "Calculator" in response["data"]
    assert "result" in response["data"]
    # Assertividade da Resposta
    assert response["data"]["Calculator"] == 1
    assert response["data"]["result"] == 14.25


def test_calculate_with_body_error():
    fake_request = FakeRequest(body={"something": 1})
    calculator_1 = Calculator1()

    with raises(Exception) as excinfo:
        calculator_1.calculate(fake_request)

    assert str(excinfo.value) == "body mal formatado!"
