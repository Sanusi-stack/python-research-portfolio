from privacy_data_screening.screening import screen_text


def test_redacts_email():
    text = "Contact me at alex@example.com"
    result = screen_text(text)
    assert "[REDACTED EMAIL]" in result
    assert "alex@example.com" not in result


def test_redacts_phone():
    text = "Call me on 07700900123"
    result = screen_text(text)
    assert "[REDACTED PHONE]" in result
    assert "07700900123" not in result


def test_preserves_text_without_personal_data():
    text = "This is a general research statement."
    assert screen_text(text) == text
