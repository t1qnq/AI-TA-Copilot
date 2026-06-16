"""
Test suite for src/tools.py — /tldr summarization pipeline.

Tests cover:
- Pre-processing: group_messages_by_thread, format_thread_for_prompt, preprocess_messages
- Pydantic schema validation: ThreadSummary, TLDRResponse
- tool_summarize_chat with mock LLM (no API key needed)
- Edge cases: empty input, invalid data, single message

Run: pytest tests/test_tools.py -v
"""

import json
import pytest
from unittest.mock import patch, MagicMock

from src.tools import (
    group_messages_by_thread,
    format_thread_for_prompt,
    preprocess_messages,
    tool_summarize_chat,
    ThreadSummary,
    TLDRResponse,
    MOCK_MESSAGES,
)


# =============================================================================
# FIXTURES — Test data
# =============================================================================

@pytest.fixture
def sample_messages():
    """Standard test messages with 2 threads."""
    return [
        {
            "message_id": "1",
            "thread_id": "thread_backend",
            "user_name": "Alice",
            "content": "Nên dùng FastAPI hay Flask?",
            "timestamp": "10:00"
        },
        {
            "message_id": "2",
            "thread_id": "thread_backend",
            "user_name": "Bob",
            "content": "Chốt FastAPI nhé",
            "timestamp": "10:05"
        },
        {
            "message_id": "3",
            "thread_id": "thread_db",
            "user_name": "Charlie",
            "content": "PostgreSQL hay MongoDB?",
            "timestamp": "10:10"
        },
        {
            "message_id": "4",
            "thread_id": "thread_db",
            "user_name": "Alice",
            "content": "Mình thích MongoDB hơn",
            "timestamp": "10:12"
        },
        {
            "message_id": "5",
            "thread_id": "thread_db",
            "user_name": "Bob",
            "content": "Không, PostgreSQL an toàn hơn",
            "timestamp": "10:15"
        },
    ]


@pytest.fixture
def empty_messages():
    return []


@pytest.fixture
def single_message():
    return [
        {
            "message_id": "1",
            "thread_id": "thread_single",
            "user_name": "Alice",
            "content": "Hello world",
            "timestamp": "10:00"
        }
    ]


@pytest.fixture
def mock_llm_response():
    """Mock response from LLM."""
    return {
        "summary": [
            {
                "thread_id": "thread_backend",
                "main_discussion": "Chọn framework backend",
                "status": "Đã chốt",
                "conclusion": "Chốt dùng FastAPI"
            },
            {
                "thread_id": "thread_db",
                "main_discussion": "Chọn database",
                "status": "Chưa chốt",
                "conclusion": "Đang thảo luận, chưa có quyết định cuối"
            }
        ]
    }


# =============================================================================
# SECTION A: Pre-processing Tests
# =============================================================================

class TestGroupMessagesByThread:
    """Tests for group_messages_by_thread function."""

    def test_groups_by_thread_id(self, sample_messages):
        """Messages should be grouped by thread_id."""
        result = group_messages_by_thread(sample_messages)
        assert len(result) == 2
        assert "thread_backend" in result
        assert "thread_db" in result

    def test_correct_message_count_per_thread(self, sample_messages):
        """Each thread should have correct number of messages."""
        result = group_messages_by_thread(sample_messages)
        assert len(result["thread_backend"]) == 2
        assert len(result["thread_db"]) == 3

    def test_messages_sorted_by_timestamp(self, sample_messages):
        """Messages within each thread should be sorted by timestamp."""
        result = group_messages_by_thread(sample_messages)
        backend_msgs = result["thread_backend"]
        assert backend_msgs[0]["timestamp"] < backend_msgs[1]["timestamp"]

    def test_empty_input(self, empty_messages):
        """Empty input should return empty dict."""
        result = group_messages_by_thread(empty_messages)
        assert result == {}

    def test_single_message(self, single_message):
        """Single message should be grouped correctly."""
        result = group_messages_by_thread(single_message)
        assert len(result) == 1
        assert len(result["thread_single"]) == 1

    def test_unknown_thread_id(self):
        """Messages without thread_id should be grouped under 'unknown'."""
        messages = [
            {"message_id": "1", "user_name": "Alice", "content": "Test", "timestamp": "10:00"}
        ]
        result = group_messages_by_thread(messages)
        assert "unknown" in result


class TestFormatThreadForPrompt:
    """Tests for format_thread_for_prompt function."""

    def test_format_single_message(self):
        """Single message should be formatted correctly."""
        messages = [
            {"timestamp": "10:00", "user_name": "Alice", "content": "Hello"}
        ]
        result = format_thread_for_prompt("test_thread", messages)
        assert "=== THREAD: test_thread ===" in result
        assert "[10:00] Alice: Hello" in result
        assert "=== END THREAD ===" in result

    def test_format_multiple_messages(self, sample_messages):
        """Multiple messages should be formatted in order."""
        thread_msgs = [
            {"timestamp": "10:00", "user_name": "Alice", "content": "Msg1"},
            {"timestamp": "10:05", "user_name": "Bob", "content": "Msg2"},
        ]
        result = format_thread_for_prompt("test", thread_msgs)
        assert "[10:00] Alice: Msg1" in result
        assert "[10:05] Bob: Msg2" in result

    def test_missing_fields(self):
        """Missing fields should use defaults."""
        messages = [{"message_id": "1"}]
        result = format_thread_for_prompt("test", messages)
        assert "[??:??] Unknown: " in result


class TestPreprocessMessages:
    """Tests for preprocess_messages function."""

    def test_returns_string(self, sample_messages):
        """Should return a string."""
        result = preprocess_messages(sample_messages)
        assert isinstance(result, str)

    def test_contains_all_threads(self, sample_messages):
        """Output should contain all thread headers."""
        result = preprocess_messages(sample_messages)
        assert "=== THREAD: thread_backend ===" in result
        assert "=== THREAD: thread_db ===" in result

    def test_empty_input(self, empty_messages):
        """Empty input should return empty string."""
        result = preprocess_messages(empty_messages)
        assert result == ""


# =============================================================================
# SECTION B: Pydantic Schema Tests
# =============================================================================

class TestThreadSummary:
    """Tests for ThreadSummary Pydantic model."""

    def test_valid_creation(self):
        """Should create valid ThreadSummary."""
        summary = ThreadSummary(
            thread_id="test",
            main_discussion="Testing",
            status="Đã chốt",
            conclusion="Done"
        )
        assert summary.thread_id == "test"
        assert summary.status == "Đã chốt"

    def test_missing_fields(self):
        """Should raise validation error for missing required fields."""
        with pytest.raises(Exception):
            ThreadSummary()


class TestTLDRResponse:
    """Tests for TLDRResponse Pydantic model."""

    def test_valid_creation(self, mock_llm_response):
        """Should create valid TLDRResponse."""
        response = TLDRResponse(**mock_llm_response)
        assert len(response.summary) == 2

    def test_empty_summary(self):
        """Should accept empty summary list."""
        response = TLDRResponse(summary=[])
        assert response.summary == []


# =============================================================================
# SECTION C: tool_summarize_chat Tests (with Mock LLM)
# =============================================================================

class TestToolSummarizeChat:
    """Tests for tool_summarize_chat function."""

    @patch('src.tools.ChatOpenAI')
    @patch('src.tools.QWEN_API_KEY', 'fake-key')
    def test_success_with_mock_llm(self, mock_llm_class, sample_messages, mock_llm_response):
        """Should return success with valid response."""
        import json
        
        # Setup mock LLM response with content and response_metadata
        mock_llm_response_obj = MagicMock()
        mock_llm_response_obj.content = json.dumps(mock_llm_response)
        mock_llm_response_obj.response_metadata = {
            "token_usage": {
                "prompt_tokens": 100,
                "completion_tokens": 50,
                "total_tokens": 150
            }
        }
        
        mock_llm = MagicMock()
        mock_llm.invoke.return_value = mock_llm_response_obj
        mock_llm_class.return_value = mock_llm

        # Mock the prompt template and parser
        with patch('src.tools.JsonOutputParser') as mock_parser:
            with patch('src.tools.ChatPromptTemplate') as mock_prompt:
                mock_parser_instance = MagicMock()
                mock_parser_instance.get_format_instructions.return_value = "JSON format"
                mock_parser_instance.parse.return_value = mock_llm_response
                mock_parser.return_value = mock_parser_instance

                mock_prompt_instance = MagicMock()
                mock_prompt_instance.format_messages.return_value = [{"role": "user", "content": "test"}]
                mock_prompt.from_messages.return_value = mock_prompt_instance

                result = tool_summarize_chat(sample_messages)

                assert result["status"] == "success"
                assert "summary" in result["data"]
                assert "processing_time_sec" in result["metrics"]
                assert "token_usage" in result["metrics"]

    def test_empty_input(self, empty_messages):
        """Empty messages list should return error with empty summary."""
        result = tool_summarize_chat(empty_messages)
        assert result["status"] == "error"
        assert result["data"] == {"summary": []}

    def test_no_messages_no_room_id(self):
        """No messages and no room_id should return error."""
        result = tool_summarize_chat()
        assert result["status"] == "error"
        assert "room_id is required" in result["data"].get("error", "")

    @patch('src.tools.QWEN_API_KEY', None)
    def test_missing_api_key(self, sample_messages):
        """Should return error when API key is missing."""
        result = tool_summarize_chat(sample_messages)
        assert result["status"] == "error"
        assert "QWEN_API_KEY" in result["data"]["error"]

    def test_metrics_has_processing_time(self, sample_messages):
        """Result should include processing_time_sec metric."""
        # This will fail due to missing API key, but we can check error metrics
        result = tool_summarize_chat(sample_messages)
        assert "metrics" in result
        assert "processing_time_sec" in result["metrics"]
        assert isinstance(result["metrics"]["processing_time_sec"], float)


# =============================================================================
# SECTION D: MOCK_MESSAGES Integration Tests
# =============================================================================

class TestMockMessages:
    """Tests using MOCK_MESSAGES data."""

    def test_mock_messages_has_multiple_threads(self):
        """MOCK_MESSAGES should have at least 2 threads."""
        threads = group_messages_by_thread(MOCK_MESSAGES)
        assert len(threads) >= 2

    def test_mock_messages_has_decided_thread(self):
        """MOCK_MESSAGES should have a thread with 'chốt' keyword."""
        all_content = " ".join([m["content"] for m in MOCK_MESSAGES])
        assert "chốt" in all_content.lower() or "chot" in all_content.lower()

    def test_mock_messages_has_arguing_thread(self):
        """MOCK_MESSAGES should have a thread with disagreement."""
        db_msgs = [m for m in MOCK_MESSAGES if m["thread_id"] == "thread_B_database"]
        assert len(db_msgs) >= 3  # Multiple conflicting opinions

    def test_mock_messages_has_offtopic_thread(self):
        """MOCK_MESSAGES should have off-topic messages."""
        off_topic = [m for m in MOCK_MESSAGES if m["thread_id"] == "thread_C_offtopic"]
        assert len(off_topic) >= 1

    def test_preprocess_mock_messages(self):
        """Preprocessing MOCK_MESSAGES should produce valid output."""
        result = preprocess_messages(MOCK_MESSAGES)
        assert isinstance(result, str)
        assert len(result) > 0
        assert "thread_A_backend" in result
        assert "thread_B_database" in result
        assert "thread_C_offtopic" in result


# =============================================================================
# Run tests
# =============================================================================

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
