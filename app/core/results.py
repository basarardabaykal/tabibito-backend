from dataclasses import dataclass


@dataclass
class SuccessResult[T]:
    detail: str
    data: T | None = None
