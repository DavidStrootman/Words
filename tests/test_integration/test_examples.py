import os
from pathlib import Path
import pytest
import sys
from words.interpreter.interpret import Interpreter


class TestExamples:
    @pytest.fixture(scope="session")
    def set_up(self):
        # Move into examples/words
        os.chdir("../examples/words")

        sys.setrecursionlimit(4000)

    def test_ackermann(self, set_up):
        result = Interpreter.interpret_file(Path("./ackermann.word"), init=[])
        assert result == 125

    def test_fibonacci(self, set_up):
        result = Interpreter.interpret_file(Path("./fibonacci.word"), init=[])
        assert result == 55

    def test_loop(self, set_up):
        result = Interpreter.interpret_file(Path("./loop.word"), init=[])
        assert result == 980700

    def test_rec(self, set_up):
        result = Interpreter.interpret_file(Path("./rec.word"), init=[])
        assert result is True
