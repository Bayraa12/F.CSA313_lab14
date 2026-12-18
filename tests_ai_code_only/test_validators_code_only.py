import pytest
from validators import is_valid_email, password_strength


@pytest.mark.parametrize(
    "email, expected",
    [
        # Эерэг тохиолдлууд
        ("sample@example.com", True),
        ("sample@domain.org", True),
        ("sample@sub.test.com", True),

        # Сөрөг тохиолдлууд
        ("sample.example.com", False),
        ("sample@test.com", False),
        ("@test.com", False),
        ("", False),

        # Зааг болон онцгой тохиолдлууд
        ("@", True),
        ("sample@", True),
        ("@example.com", True),
        ("a@@example.com", True),
        ("a@@test.com", False),
        ("sample@TEST.COM", True),
        ("sample@test.com ", True),
        ("sample@test.com.org", True),
    ],
)
def test_is_valid_email(email, expected):
    assert is_valid_email(email) is expected


@pytest.mark.parametrize(
    "pw, expected",
    [
        # Сул нууц үг
        ("", "weak"),
        ("a", "weak"),
        ("1", "weak"),
        ("abc1234", "weak"),
        ("1234567", "weak"),
        ("abcdefg", "weak"),

        # Дунд зэргийн нууц үг
        ("abcdefgh", "medium"),
        ("12345678", "medium"),
        ("!!!!!!!!", "medium"),
        ("abcd!!!!", "medium"),
        ("1234!!!!", "medium"),

        # Хүчтэй нууц үг
        ("abcd1234", "strong"),
        ("abcdefg1", "strong"),
        ("a1234567", "strong"),
        ("abc12345!", "strong"),

        # Уртны зааг: 7, 8, 9 тэмдэгт
        ("ab12345", "weak"),
        ("ab123456", "strong"),
        ("ab1234567", "strong"),

        # Онцгой тохиолдлууд
        ("        ", "medium"),
        ("a1      ", "strong"),
        ("абвг1234", "strong"),
        ("abcdefg²", "strong"),
    ],
)
def test_password_strength(pw, expected):
    assert password_strength(pw) == expected