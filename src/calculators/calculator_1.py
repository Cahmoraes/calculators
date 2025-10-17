from __future__ import annotations

from typing import Any, Dict

from src.errors.http_unprocessable_entity_error import HttpUnprocessableEntityError

from .request_like_protocol import RequestLike


class Calculator1:
    def calculate(self, request: RequestLike) -> Dict:
        body = request.json
        input_number = self.__validate_body(body)
        splitted_number = self.__splitted_number(input_number)
        first_process_result = self.__first_process(splitted_number)
        second_process_result = self.__second_process(splitted_number)
        calc_result = first_process_result + second_process_result + splitted_number
        return self.__format_response(calc_result)

    def __validate_body(self, body: Any) -> float:
        if "number" not in body:
            raise HttpUnprocessableEntityError("body mal formatado!")
        input_data = body["number"]
        return input_data

    def __splitted_number(self, input_number: float) -> float:
        return input_number / 3

    def __first_process(self, first_number: float) -> float:
        first_part = (first_number / 4) + 7
        second_part = (first_part**2) * 0.257
        return second_part

    def __second_process(self, second_number: float) -> float:
        first_part = second_number**2.121
        second_part = (first_part / 5) + 1
        return second_part

    def __format_response(self, calc_result: float) -> Dict:
        return {"data": {"Calculator": 1, "result": round(calc_result, 2)}}
