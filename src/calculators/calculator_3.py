from typing import Any, Dict, List

from src.calculators.request_like_protocol import RequestLike
from src.drivers.interfaces.driver_handler_interface import DriverHandlerInterface
from src.errors.http_bad_request_error import HttpBadRequestError
from src.errors.http_unprocessable_entity_error import HttpUnprocessableEntityError


class Calculator3:
    def __init__(self, driver_handler: DriverHandlerInterface) -> None:
        self.__driver_handler = driver_handler

    def calculate(self, request: RequestLike) -> Dict:
        body = request.json
        input_data = self.__validate_body(body)
        variance = self.__calculate_variance(input_data)
        multiplication = self.__calculate_multiplication(input_data)
        self.__verify_results(variance, multiplication)
        return self.__format_response(variance)

    def __validate_body(self, body: Any) -> List[float]:
        if "numbers" not in body:
            raise HttpUnprocessableEntityError("body mal formatado!")
        return body["numbers"]

    def __calculate_variance(self, numbers: List[float]) -> float:
        print(numbers)
        return self.__driver_handler.variance(numbers)

    def __calculate_multiplication(self, numbers: List[float]) -> float:
        multiplication = 1
        for num in numbers:
            multiplication *= num
        return multiplication

    def __verify_results(self, variance: float, multiplication: float) -> None:
        if variance < multiplication:
            raise HttpBadRequestError(
                "Falha no processo: Variância menor que multiplicação"
            )

    def __format_response(self, variance: float) -> Dict:
        return {"data": {"Calculator": 3, "value": variance, "Success": True}}
