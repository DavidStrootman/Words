from pathlib import Path
import pytest
import sys
from words.interpreter.interpret import Interpreter


@pytest.fixture(scope="session")
def examples_dir():
    return Path(__file__).resolve().parents[2] / "examples" / "words"


class TestExamples:
    @pytest.fixture(scope="session")
    def setup(self):
        sys.setrecursionlimit(4000)

    def test_ackermann(self, setup, examples_dir):
        result = Interpreter.interpret_file(examples_dir / "ackermann.word", init=[])
        assert result == 125

    def test_fibonacci(self, setup, examples_dir):
        result = Interpreter.interpret_file(examples_dir / "fibonacci.word", init=[15])
        assert result == 610

    def test_loop(self, setup, examples_dir):
        result = Interpreter.interpret_file(examples_dir / "loop.word", init=[])
        assert result == 980700

    def test_rec(self, setup, examples_dir):
        result = Interpreter.interpret_file(examples_dir / "rec.word", init=[])
        assert result is True
