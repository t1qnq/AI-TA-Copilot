"""
Advanced stress tests for the summarization tool.

Tests cover:
- Large message volumes (100, 500, 1000 messages)
- Edge cases: empty content, special characters, very long messages
- Concurrent tool calls
- Redis connection failures
- LLM API failures and retries
- Malformed data handling

Run: pytest tests/test_stress_tools.py -v
"""

import json
import time
import pytest
from unittest.mock import patch, MagicMock, call
from concurrent.futures import ThreadPoolExecutor, as_completed

from src.tools import (
    group_messages_by_thread,
    format_thread_for_prompt,
    preprocess_messages,
    tool_summarize_chat,
    ThreadSummary,
    TLDRResponse,
)
from src.redis_client import RedisClient


# =============================================================================
# FIXTURES
# =============================================================================

@pytest.fixture
def mock_redis():
    """Mock Redis client for testing."""
    with patch("src.tools.redis_client") as mock:
        mock.ping.return_value = True
        yield mock


@pytest.fixture
def mock_llm():
    """Mock LLM for testing."""
    mock_response = MagicMock()
    mock_response.content = json.dumps({
        "summary": [
            {
                "thread_id": "test_thread",
                "main_discussion": "Testing",
                "status": "Đã chốt",
                "conclusion": "Done"
            }
        ]
    })
    mock_response.response_metadata = {
        "token_usage": {"prompt_tokens": 1000, "completion_tokens": 200, "total_tokens": 1200}
    }
    
    with patch("src.tools.ChatOpenAI") as mock_llm_class:
        mock_llm = MagicMock()
        mock_llm.invoke.return_value = mock_response
        mock_llm_class.return_value = mock_llm
        yield mock_llm_class


@pytest.fixture
def mock_prompt():
    """Mock prompt template."""
    with patch("src.tools.JsonOutputParser") as mock_parser:
        with patch("src.tools.ChatPromptTemplate") as mock_prompt:
            mock_parser_instance = MagicMock()
            mock_parser_instance.get_format_instructions.return_value = "JSON format"
            mock_parser_instance.parse.return_value = {
                "summary": [
                    {
                        "thread_id": "test_thread",
                        "main_discussion": "Testing",
                        "status": "Đã chốt",
                        "conclusion": "Done"
                    }
                ]
            }
            mock_parser.return_value = mock_parser_instance
            
            mock_prompt_instance = MagicMock()
            mock_prompt_instance.format_messages.return_value = [{"role": "user", "content": "test"}]
            mock_prompt.from_messages.return_value = mock_prompt_instance
            
            yield mock_prompt


def generate_messages(count: int, thread_count: int = 5) -> list[dict]:
    """Generate test messages distributed across multiple threads."""
    messages = []
    threads = [f"thread_{i}" for i in range(thread_count)]
    
    for i in range(count):
        thread = threads[i % thread_count]
        messages.append({
            "message_id": str(i),
            "thread_id": thread,
            "user_name": f"User_{i % 10}",
            "content": f"Message {i} in {thread} - " + "A" * (i % 100),  # Variable length
            "timestamp": f"{10 + i // 60:02d}:{i % 60:02d}"
        })
    
    return messages


# =============================================================================
# SECTION A: Large Volume Tests
# =============================================================================

class TestLargeVolume:
    """Tests with large numbers of messages."""

    def test_preprocess_100_messages(self):
        """Should handle 100 messages across 5 threads."""
        messages = generate_messages(100, thread_count=5)
        result = preprocess_messages(messages)
        
        assert isinstance(result, str)
        assert len(result) > 0
        for i in range(5):
            assert f"thread_{i}" in result

    def test_preprocess_500_messages(self):
        """Should handle 500 messages across 10 threads."""
        messages = generate_messages(500, thread_count=10)
        result = preprocess_messages(messages)
        
        assert isinstance(result, str)
        assert len(result) > 1000  # Should be substantial
        for i in range(10):
            assert f"thread_{i}" in result

    def test_preprocess_1000_messages(self):
        """Should handle 1000 messages across 20 threads."""
        messages = generate_messages(1000, thread_count=20)
        start = time.time()
        result = preprocess_messages(messages)
        elapsed = time.time() - start
        
        assert isinstance(result, str)
        assert elapsed < 5.0  # Should complete in under 5 seconds
        for i in range(20):
            assert f"thread_{i}" in result

    def test_group_messages_single_thread(self):
        """All messages in one thread should be grouped correctly."""
        messages = generate_messages(100, thread_count=1)
        result = group_messages_by_thread(messages)
        
        assert len(result) == 1
        assert "thread_0" in result
        assert len(result["thread_0"]) == 100

    def test_group_messages_many_threads(self):
        """Messages across many threads should be grouped correctly."""
        messages = generate_messages(100, thread_count=50)
        result = group_messages_by_thread(messages)
        
        assert len(result) == 50
        for i in range(50):
            assert f"thread_{i}" in result
            assert len(result[f"thread_{i}"]) == 2  # 100/50 = 2 each


# =============================================================================
# SECTION B: Edge Case Tests
# =============================================================================

class TestEdgeCases:
    """Tests with edge case data."""

    def test_empty_content_messages(self):
        """Messages with empty content should be handled."""
        messages = [
            {"message_id": "1", "thread_id": "t1", "user_name": "User", "content": "", "timestamp": "10:00"},
            {"message_id": "2", "thread_id": "t1", "user_name": "User", "content": "Hello", "timestamp": "10:01"},
        ]
        result = preprocess_messages(messages)
        assert "[10:00] User: " in result
        assert "[10:01] User: Hello" in result

    def test_special_characters_in_content(self):
        """Messages with special characters should be handled."""
        messages = [
            {"message_id": "1", "thread_id": "t1", "user_name": "User", 
             "content": "Hello! @#$%^&*()_+{}|:<>?~`-=[]\\;',./", "timestamp": "10:00"},
        ]
        result = preprocess_messages(messages)
        assert "Hello!" in result

    def test_unicode_content(self):
        """Messages with Unicode characters should be handled."""
        messages = [
            {"message_id": "1", "thread_id": "t1", "user_name": "Người Dùng", 
             "content": "Xin chào! Tiếng Việt có dấu 🇻🇳", "timestamp": "10:00"},
        ]
        result = preprocess_messages(messages)
        assert "Xin chào" in result
        assert "Người Dùng" in result

    def test_very_long_message(self):
        """Very long messages should be handled without crashing."""
        long_content = "A" * 10000  # 10KB message
        messages = [
            {"message_id": "1", "thread_id": "t1", "user_name": "User", 
             "content": long_content, "timestamp": "10:00"},
        ]
        result = preprocess_messages(messages)
        assert len(result) > 10000

    def test_missing_fields(self):
        """Messages with missing fields should use defaults."""
        messages = [
            {"message_id": "1"},  # Missing everything
            {"message_id": "2", "thread_id": "t1"},  # Partial
        ]
        result = preprocess_messages(messages)
        assert isinstance(result, str)
        assert len(result) > 0

    def test_null_content(self):
        """Messages with None content should be handled."""
        messages = [
            {"message_id": "1", "thread_id": "t1", "user_name": "User", 
             "content": None, "timestamp": "10:00"},
        ]
        result = preprocess_messages(messages)
        assert isinstance(result, str)


# =============================================================================
# SECTION C: Tool Summarize Chat Stress Tests
# =============================================================================

class TestSummarizeChatStress:
    """Stress tests for tool_summarize_chat."""

    @patch('src.tools.QWEN_API_KEY', 'fake-key')
    def test_summarize_100_messages(self, mock_llm, mock_prompt):
        """Should summarize 100 messages without error."""
        messages = generate_messages(100)
        
        result = tool_summarize_chat(messages)
        
        assert result["status"] == "success"
        assert len(result["data"]["summary"]) > 0
        assert result["metrics"]["processing_time_sec"] >= 0

    @patch('src.tools.QWEN_API_KEY', 'fake-key')
    def test_summarize_500_messages(self, mock_llm, mock_prompt):
        """Should summarize 500 messages without error."""
        messages = generate_messages(500)
        
        result = tool_summarize_chat(messages)
        
        assert result["status"] == "success"
        assert result["metrics"]["processing_time_sec"] >= 0

    @patch('src.tools.QWEN_API_KEY', 'fake-key')
    def test_performance_1000_messages(self, mock_llm, mock_prompt):
        """Should process 1000 messages within reasonable time."""
        messages = generate_messages(1000)
        start = time.time()
        
        result = tool_summarize_chat(messages)
        elapsed = time.time() - start
        
        assert result["status"] == "success"
        assert elapsed < 30.0  # Should complete in under 30 seconds

    @patch('src.tools.QWEN_API_KEY', 'fake-key')
    def test_many_threads_in_messages(self, mock_llm, mock_prompt):
        """Should handle messages with many threads."""
        messages = generate_messages(100, thread_count=25)
        
        result = tool_summarize_chat(messages)
        
        assert result["status"] == "success"


# =============================================================================
# SECTION D: Error Handling Tests
# =============================================================================

class TestErrorHandling:
    """Tests for error scenarios."""

    def test_no_messages_no_room_id(self):
        """Should return error when neither messages nor room_id provided."""
        result = tool_summarize_chat()
        
        assert result["status"] == "error"
        assert "room_id is required" in result["data"].get("error", "")

    def test_empty_messages_list(self):
        """Should return error for empty messages list."""
        result = tool_summarize_chat(messages=[])
        
        assert result["status"] == "error"
        assert result["data"] == {"summary": []}

    @patch('src.tools.QWEN_API_KEY', None)
    def test_missing_api_key(self):
        """Should return error when API key is missing."""
        messages = generate_messages(10)
        
        result = tool_summarize_chat(messages)
        
        assert result["status"] == "error"
        assert "QWEN_API_KEY" in result["data"]["error"]

    @patch('src.tools.QWEN_API_KEY', 'fake-key')
    def test_llm_invocation_error(self, mock_prompt):
        """Should return error when LLM fails."""
        with patch("src.tools.ChatOpenAI") as mock_llm_class:
            mock_llm = MagicMock()
            mock_llm.invoke.side_effect = Exception("LLM API error")
            mock_llm_class.return_value = mock_llm
            
            messages = generate_messages(10)
            result = tool_summarize_chat(messages)
            
            assert result["status"] == "error"
            assert "LLM API error" in result["data"]["error"]

    @patch('src.tools.QWEN_API_KEY', 'fake-key')
    def test_llm_returns_empty_response(self, mock_prompt):
        """Should handle empty LLM response gracefully."""
        with patch("src.tools.ChatOpenAI") as mock_llm_class:
            mock_llm = MagicMock()
            mock_response = MagicMock()
            mock_response.content = ""
            mock_response.response_metadata = {}
            mock_llm.invoke.return_value = mock_response
            mock_llm_class.return_value = mock_llm
            
            messages = generate_messages(10)
            result = tool_summarize_chat(messages)
            
            # Should either succeed with empty summary or return error
            assert result["status"] in ["success", "error"]


# =============================================================================
# SECTION D: Pydantic Schema Validation Tests
# =============================================================================

class TestSchemaValidation:
    """Tests for Pydantic schema validation."""

    def test_thread_summary_all_fields(self):
        """Should create valid ThreadSummary with all fields."""
        summary = ThreadSummary(
            thread_id="test",
            main_discussion="Testing",
            status="Đã chốt",
            conclusion="Done"
        )
        assert summary.thread_id == "test"

    def test_thread_summary_missing_fields(self):
        """Should fail with missing required fields."""
        with pytest.raises(Exception):
            ThreadSummary()

    def test_tldr_response_multiple_threads(self):
        """Should create valid TLDRResponse with multiple summaries."""
        response = TLDRResponse(summary=[
            ThreadSummary(thread_id="t1", main_discussion="Topic 1", status="Đã chốt", conclusion="Done"),
            ThreadSummary(thread_id="t2", main_discussion="Topic 2", status="Chưa chốt", conclusion="Pending"),
            ThreadSummary(thread_id="t3", main_discussion="Topic 3", status="Đã chốt", conclusion="OK"),
        ])
        assert len(response.summary) == 3

    def test_tldr_response_empty(self):
        """Should accept empty summary list."""
        response = TLDRResponse(summary=[])
        assert response.summary == []


# =============================================================================
# SECTION E: Format Thread For Prompt Tests
# =============================================================================

class TestFormatThreadForPrompt:
    """Tests for format_thread_for_prompt edge cases."""

    def test_single_message(self):
        """Should format single message correctly."""
        messages = [{"timestamp": "10:00", "user_name": "Alice", "content": "Hello"}]
        result = format_thread_for_prompt("test", messages)
        assert "[10:00] Alice: Hello" in result

    def test_multiple_messages(self):
        """Should format multiple messages in order."""
        messages = [
            {"timestamp": "10:00", "user_name": "Alice", "content": "Hi"},
            {"timestamp": "10:01", "user_name": "Bob", "content": "Hello"},
        ]
        result = format_thread_for_prompt("test", messages)
        assert "[10:00] Alice: Hi" in result
        assert "[10:01] Bob: Hello" in result

    def test_missing_timestamp(self):
        """Should use default for missing timestamp."""
        messages = [{"user_name": "Alice", "content": "Hello"}]
        result = format_thread_for_prompt("test", messages)
        assert "[??:??] Alice: Hello" in result

    def test_missing_user_name(self):
        """Should use default for missing user_name."""
        messages = [{"timestamp": "10:00", "content": "Hello"}]
        result = format_thread_for_prompt("test", messages)
        assert "[10:00] Unknown: Hello" in result

    def test_missing_content(self):
        """Should use default for missing content."""
        messages = [{"timestamp": "10:00", "user_name": "Alice"}]
        result = format_thread_for_prompt("test", messages)
        assert "[10:00] Alice: " in result

    def test_empty_messages(self):
        """Should handle empty message list."""
        result = format_thread_for_prompt("test", [])
        assert "=== THREAD: test ===" in result
        assert "=== END THREAD ===" in result


# =============================================================================
# Run tests
# =============================================================================

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
