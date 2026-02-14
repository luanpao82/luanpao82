"""에이전트 모듈 테스트 (API 호출 없이 구조 테스트)"""

from unittest.mock import MagicMock, patch

from korean_info_agent.agent import KoreanInfoAgent, SYSTEM_PROMPT


def test_system_prompt_contains_knowledge_placeholder():
    assert "{knowledge_base}" in SYSTEM_PROMPT


def test_agent_initialization():
    with patch("korean_info_agent.agent.Anthropic"):
        agent = KoreanInfoAgent(api_key="test-key")
        assert agent.model == "claude-sonnet-4-20250514"
        assert agent.conversation_history == []
        assert "{knowledge_base}" not in agent.system_prompt


def test_agent_reset_conversation():
    with patch("korean_info_agent.agent.Anthropic"):
        agent = KoreanInfoAgent(api_key="test-key")
        agent.conversation_history = [{"role": "user", "content": "test"}]
        agent.reset_conversation()
        assert agent.conversation_history == []


def test_agent_get_categories():
    with patch("korean_info_agent.agent.Anthropic"):
        agent = KoreanInfoAgent(api_key="test-key")
        categories = agent.get_categories()
        assert "health_insurance" in categories
        assert "tax" in categories
        assert "government_benefits" in categories
        assert "immigration" in categories


def test_agent_chat_adds_to_history():
    mock_response = MagicMock()
    mock_response.content = [MagicMock(text="테스트 응답입니다.")]

    mock_client = MagicMock()
    mock_client.messages.create.return_value = mock_response

    with patch("korean_info_agent.agent.Anthropic", return_value=mock_client):
        agent = KoreanInfoAgent(api_key="test-key")
        response = agent.chat("메디케이드란 무엇인가요?")

        assert response == "테스트 응답입니다."
        assert len(agent.conversation_history) == 2
        assert agent.conversation_history[0]["role"] == "user"
        assert agent.conversation_history[0]["content"] == "메디케이드란 무엇인가요?"
        assert agent.conversation_history[1]["role"] == "assistant"
        assert agent.conversation_history[1]["content"] == "테스트 응답입니다."


def test_agent_chat_calls_api_with_correct_params():
    mock_response = MagicMock()
    mock_response.content = [MagicMock(text="응답")]

    mock_client = MagicMock()
    mock_client.messages.create.return_value = mock_response

    with patch("korean_info_agent.agent.Anthropic", return_value=mock_client):
        agent = KoreanInfoAgent(api_key="test-key")
        agent.chat("질문")

        mock_client.messages.create.assert_called_once()
        call_kwargs = mock_client.messages.create.call_args[1]
        assert call_kwargs["model"] == "claude-sonnet-4-20250514"
        assert call_kwargs["max_tokens"] == 4096
        assert call_kwargs["system"] == agent.system_prompt
        # conversation_history는 참조로 전달되므로 응답 추가 후 상태가 반영됨
        assert len(call_kwargs["messages"]) == 2


def test_agent_get_category_summary_invalid():
    with patch("korean_info_agent.agent.Anthropic"):
        agent = KoreanInfoAgent(api_key="test-key")
        result = agent.get_category_summary("invalid_category")
        assert "알 수 없는 카테고리" in result


def test_agent_conversation_maintains_history():
    mock_response = MagicMock()
    mock_response.content = [MagicMock(text="첫 번째 응답")]

    mock_client = MagicMock()
    mock_client.messages.create.return_value = mock_response

    with patch("korean_info_agent.agent.Anthropic", return_value=mock_client):
        agent = KoreanInfoAgent(api_key="test-key")

        agent.chat("첫 번째 질문")
        assert len(agent.conversation_history) == 2

        mock_response.content = [MagicMock(text="두 번째 응답")]
        agent.chat("두 번째 질문")
        assert len(agent.conversation_history) == 4

        # conversation_history는 참조로 전달되므로 최종 4개 메시지 모두 반영됨
        second_call_kwargs = mock_client.messages.create.call_args[1]
        assert len(second_call_kwargs["messages"]) == 4
