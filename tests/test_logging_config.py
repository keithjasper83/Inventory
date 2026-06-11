import json
import logging
import sys
import uuid

from src.logging_config import (
    StructuredFormatter,
    setup_logging,
    get_logger,
    CorrelationContext,
)

def test_structured_formatter_basic():
    formatter = StructuredFormatter()
    record = logging.LogRecord(
        name="test_logger",
        level=logging.INFO,
        pathname="test.py",
        lineno=10,
        msg="Test message",
        args=(),
        exc_info=None,
    )

    formatted = formatter.format(record)
    data = json.loads(formatted)

    assert "timestamp" in data
    assert data["level"] == "INFO"
    assert data["logger"] == "test_logger"
    assert data["message"] == "Test message"
    assert data["line"] == 10
    assert "correlation_id" not in data
    assert "extra" not in data
    assert "exception" not in data

def test_structured_formatter_with_extras():
    formatter = StructuredFormatter()
    record = logging.LogRecord(
        name="test_logger",
        level=logging.ERROR,
        pathname="test.py",
        lineno=10,
        msg="Error message",
        args=(),
        exc_info=None,
    )

    record.correlation_id = "test-corr-id"
    record.extra_data = {"user_id": 123}

    try:
        raise ValueError("test error")
    except ValueError:
        record.exc_info = sys.exc_info()

    formatted = formatter.format(record)
    data = json.loads(formatted)

    assert data["correlation_id"] == "test-corr-id"
    assert data["extra"] == {"user_id": 123}
    assert "Traceback" in data["exception"]
    assert "ValueError: test error" in data["exception"]

def test_setup_logging():
    root_logger = logging.getLogger()

    # Store original handlers and level to restore later
    original_handlers = root_logger.handlers[:]
    original_level = root_logger.level

    try:
        # Add a dummy handler to test removal
        dummy_handler = logging.NullHandler()
        root_logger.addHandler(dummy_handler)

        setup_logging(level="DEBUG")

        assert root_logger.level == logging.DEBUG
        assert len(root_logger.handlers) == 1

        handler = root_logger.handlers[0]
        assert isinstance(handler, logging.StreamHandler)
        assert handler.stream == sys.stdout
        assert isinstance(handler.formatter, StructuredFormatter)
    finally:
        # Clean up to not break other tests
        for handler in root_logger.handlers[:]:
            root_logger.removeHandler(handler)
        for handler in original_handlers:
            root_logger.addHandler(handler)
        root_logger.setLevel(original_level)

def test_get_logger():
    logger = get_logger("my_test_logger")
    assert logger.name == "my_test_logger"
    assert isinstance(logger, logging.Logger)

def test_correlation_context():
    # Get initial factory
    initial_factory = logging.getLogRecordFactory()

    test_id = str(uuid.uuid4())

    with CorrelationContext(correlation_id=test_id) as corr_id:
        assert corr_id == test_id

        # In context, factory should add correlation_id
        current_factory = logging.getLogRecordFactory()
        assert current_factory != initial_factory

        record = current_factory("test", logging.INFO, "test.py", 1, "msg", (), None)
        assert record.correlation_id == test_id

    # After context, factory should be restored
    assert logging.getLogRecordFactory() == initial_factory

def test_correlation_context_no_id_provided():
    with CorrelationContext() as corr_id:
        assert corr_id is not None
        assert isinstance(corr_id, str)

        current_factory = logging.getLogRecordFactory()
        record = current_factory("test", logging.INFO, "test.py", 1, "msg", (), None)
        assert record.correlation_id == corr_id
