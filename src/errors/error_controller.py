from typing import Dict

from .http_bad_request_error import HttpBadRequestError
from .http_unprocessable_entity_error import HttpUnprocessableEntityError


def handle_errors(error: Exception) -> Dict:
    if isinstance(error, (HttpUnprocessableEntityError, HttpBadRequestError)):
        return {
            "status_code": error.status_code,
            "body": {"errors": [{"title": error.name, "details": error.message}]},
        }
    return {
        "status_code": 500,
        "body": [{"title": "Server Error", "details": str(error)}],
    }
