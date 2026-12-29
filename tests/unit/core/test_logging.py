import logging

from agent2agent.core.logging import JsonFormatter, new_correlation_id


def test_new_correlation_id():
    value = new_correlation_id()
    assert len(value) == 32


def test_json_formatter_contains_correlation_id():
    record = logging.LogRecord("test", logging.INFO, __file__, 1, "hello", (), None)
    record.correlation_id = "abc"
    output = JsonFormatter().format(record)
    assert '"correlation_id": "abc"' in output
