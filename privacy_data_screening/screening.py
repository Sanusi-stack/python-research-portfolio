import re


def redact_email(text):
    """Replace email addresses with a redaction label."""
    pattern = r'\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b'
    return re.sub(pattern, '[REDACTED EMAIL]', text)


def redact_phone(text):
    """Replace simple phone number patterns with a redaction label."""
    pattern = r'\b(?:\+?\d[\d\s()-]{7,}\d)\b'
    return re.sub(pattern, '[REDACTED PHONE]', text)


def screen_text(text):
    """Apply the available screening functions to a text."""
    text = redact_email(text)
    text = redact_phone(text)
    return text
