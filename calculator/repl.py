from typing import Callable, Iterable, Optional, Tuple
from . import operations as ops

HELP_TEXT = (
    "Available operations: add (+), sub (-), mul (*), div (/)\n"
    "Enter: <number> <operation> <number>\n"
    "Type 'help' to see this message again, or 'quit' to exit."
)

ALIASES = {
    "add": "add", "+": "add",
    "sub": "sub", "-": "sub",
    "mul": "mul", "*": "mul",
    "div": "div", "/": "div",
}


def parse_command(line: str) -> Tuple[str, float, float]:
    parts = line.strip().split()
    if len(parts) == 0:
        raise ValueError("no input provided.")

    head = parts[0].lower()
    if head in {"quit", "exit"}:
        raise SystemExit()

    if head == "help":
        return ("help", 0.0, 0.0)

    if len(parts) != 3:
        raise ValueError("expected format: <number> <operation> <number>")

    a_str, op_token, b_str = parts  
    op_key = ALIASES.get(op_token.lower())
    if op_key is None:
        raise ValueError(f"unknown operation: {op_token}")

    try:
        a = float(a_str)
        b = float(b_str)
    except ValueError as exc:
        raise ValueError("both operands must be numbers") from exc

    return (op_key, a, b)


def evaluate(op_key: str, a: float, b: float) -> float:
    if op_key == "add":
        return ops.add(a, b)
    if op_key == "sub":
        return ops.sub(a, b)
    if op_key == "mul":
        return ops.mul(a, b)
    if op_key == "div":
        return ops.div(a, b)
    raise ValueError(f"unsupported operation: {op_key}")


def main(io_in: Optional[Iterable[str]] = None, io_out: Optional[Callable[[str], None]] = None) -> None:
    def _print(msg: str) -> None:
        if io_out:
            io_out(msg)
        else:
            print(msg)

    def _input(prompt: str) -> str:
        if io_in is not None:
            try:
                return next(_in_iter)  
            except StopIteration:
                raise SystemExit()
        else:
            return input(prompt)

    _print(HELP_TEXT)
    if io_in is not None:
        _in_iter = iter(io_in)

    while True:
        try:
            line = _input("> ")
            op_key, a, b = parse_command(line)
            if op_key == "help":
                _print(HELP_TEXT)
                continue

            try:
                result = evaluate(op_key, a, b)
                _print(f"= {result}")
            except ZeroDivisionError as zde:
                _print(f"Error: {zde}")
            except Exception as e:
                _print(f"Error: {e}")

        except SystemExit:
            _print("Goodbye")
            break
        except ValueError as ve:
            _print(f"Error: {ve}")
        except KeyboardInterrupt:
            _print("\nGoodbye")
            break
