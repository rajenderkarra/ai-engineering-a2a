from agent2agent.clients.a2a_client import A2AAgentClient


def test_make_message(test_settings):
    message = A2AAgentClient.make_message("Hello")
    assert message.role.value == "user"
    assert message.parts
    assert message.message_id
