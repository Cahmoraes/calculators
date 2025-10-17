from typing import Protocol, Any, runtime_checkable


@runtime_checkable
class RequestLike(Protocol):
    json: Any
