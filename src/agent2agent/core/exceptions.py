class ConfigurationError(RuntimeError):
    """Raised when application configuration is missing or invalid."""


class AgentConnectionError(RuntimeError):
    """Raised when an A2A agent cannot be reached."""


class AgentDiscoveryError(RuntimeError):
    """Raised when an agent card cannot be discovered."""


class A2ACommunicationError(RuntimeError):
    """Raised when A2A message communication fails."""


class AgentExecutionError(RuntimeError):
    """Raised when agent execution fails."""


class ToolExecutionError(RuntimeError):
    """Raised when an agent tool fails."""


class ResponseParsingError(ValueError):
    """Raised when an A2A response cannot be parsed safely."""
