from typing import Union

Number = Union[int, float]

def add(a: Number, b: Number) -> float:
    return float(a) + float(b)

def sub(a: Number, b: Number) -> float:
    return float(a) - float(b)

def mul(a: Number, b: Number) -> float:
    return float(a) * float(b)

def div(a: Number, b: Number) -> float:
    b = float(b)
    if b == 0.0:
        raise ZeroDivisionError("division by zero")
    return float(a) / b
