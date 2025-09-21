import pytest
from calculator.repl import parse_command, evaluate, main, HELP_TEXT


def run_repl_scripted(inputs):
    outputs = []
    main(io_in=iter(inputs), io_out=outputs.append)
    return outputs


@pytest.mark.parametrize(
    "line,expected",
    [
        ("1 + 2", ("add", 1.0, 2.0)),
        ("1 add 2", ("add", 1.0, 2.0)),
        ("2 - 1", ("sub", 2.0, 1.0)),
        ("2 sub 1", ("sub", 2.0, 1.0)),
        ("2 * 3", ("mul", 2.0, 3.0)),
        ("2 mul 3", ("mul", 2.0, 3.0)),
        ("6 / 2", ("div", 6.0, 2.0)),
        ("6 div 2", ("div", 6.0, 2.0)),
        ("help", ("help", 0.0, 0.0)),
    ],
)
def test_parse_valid(line, expected):
    assert parse_command(line) == expected


@pytest.mark.parametrize(
    "line,err",
    [
        ("", "no input provided"),
        ("1 bogus 2", "unknown operation"),
        ("1 +", "expected format"),
        ("one + 2", "both operands must be numbers"),
        ("1 2", "expected format"),
    ],
)
def test_parse_invalid(line, err):
    with pytest.raises(ValueError) as ei:
        parse_command(line)
    assert err in str(ei.value)


def test_evaluate_all_ops():
    assert evaluate("add", 1, 2) == 3.0
    assert evaluate("sub", 5, 3) == 2.0
    assert evaluate("mul", 2, 4) == 8.0
    assert evaluate("div", 6, 2) == 3.0


def test_evaluate_unsupported():
    with pytest.raises(ValueError):
        evaluate("pow", 2, 3)


def test_repl_happy_path_and_help():
    outputs = run_repl_scripted(["help", "2 + 3", "quit"])
    assert HELP_TEXT in outputs[0]
    assert HELP_TEXT in outputs[1]
    assert "= 5.0" in outputs[2]
    assert outputs[-1].strip().endswith("Goodbye")


def test_repl_errors_and_div_zero():
    outputs = run_repl_scripted(["1 +", "1 / 0", "1 bogus 2", "quit"])
    assert any("expected format" in line for line in outputs)
    assert any("division by zero" in line for line in outputs)
    assert any("unknown operation" in line for line in outputs)
    assert outputs[-1].strip().endswith("Goodbye")
