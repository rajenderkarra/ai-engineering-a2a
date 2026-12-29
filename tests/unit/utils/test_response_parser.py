import pytest

from agent2agent.core.exceptions import ResponseParsingError
from agent2agent.utils.response_parser import extract_task_text


class Root:
    def __init__(self, text):
        self.text = text


class Part:
    def __init__(self, text):
        self.root = Root(text)


class Artifact:
    def __init__(self, text):
        self.parts = [Part(text)]


class Task:
    def __init__(self, text):
        self.artifacts = [Artifact(text)]


def test_extract_task_text():
    assert extract_task_text(Task("Hello")) == "Hello"


def test_extract_tuple_task_text():
    assert extract_task_text((Task("Tuple"), object())) == "Tuple"


def test_missing_artifacts():
    with pytest.raises(ResponseParsingError):
        extract_task_text(object())
