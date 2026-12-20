from dataclasses import dataclass


@dataclass
class DetailedResult[T]:
    is_successful: bool
    message: str
    data: T | None = None
