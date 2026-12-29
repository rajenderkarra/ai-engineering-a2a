from agent2agent.core.exceptions import ConfigurationError


def test_exception_chaining():
    try:
        raise ConfigurationError("missing") from ValueError("root")
    except ConfigurationError as exc:
        assert isinstance(exc.__cause__, ValueError)
