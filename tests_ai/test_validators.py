import sys
from pathlib import Path

import pytest

# Төслийн үндсэн хавтсаас validators модулийг импортлох
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from validators import is_valid_email, password_strength


# ============================================================
# is_valid_email — НЭГЖИЙН ТЕСТҮҮД
# ============================================================


@pytest.mark.parametrize(
    "email",
    [
        "a@b.co",
        "demo@domain.example",
        "a.b@domain.example",
        "a@sub.domain.example",
        "a@test.example",
        "a@test.com.invalid",
    ],
)
def test_email_valid(email):
    """Бүх дөрвөн шаардлагыг хангасан email зөвшөөрөгдөнө."""
    assert is_valid_email(email) is True


@pytest.mark.parametrize(
    "email",
    [
        "",
        "abc",
        "a.example",
    ],
)
def test_email_without_at_sign(email):
    """Шаардлага 1: @ тэмдэгт байхгүй бол False."""
    assert is_valid_email(email) is False


@pytest.mark.parametrize(
    "email",
    [
        "a@@b.example",
        "a@b@c.example",
    ],
)
def test_email_multiple_at_signs(email):
    """Шаардлага 1: Нэгээс олон @ тэмдэгт байвал False."""
    assert is_valid_email(email) is False


@pytest.mark.parametrize(
    "email",
    [
        "a@b",
        "a.b@c",
        "a@",
    ],
)
def test_email_domain_without_dot(email):
    """Шаардлага 2: @-ийн дараах хэсэгт цэг байх ёстой."""
    assert is_valid_email(email) is False


@pytest.mark.parametrize(
    "email",
    [
        "@b.example",
    ],
)
def test_email_empty_local_part(email):
    """Шаардлага 3: @-ийн өмнөх хэсэг хоосон байж болохгүй."""
    assert is_valid_email(email) is False


@pytest.mark.parametrize(
    "email",
    [
        "a@test.com",
        "a.b@test.com",
    ],
)
def test_email_forbidden_domain(email):
    """Шаардлага 4: test.com домэйныг зөвшөөрөхгүй."""
    assert is_valid_email(email) is False


def test_email_only_at_sign():
    """Edge-case: @-ийн өмнөх болон дараах хэсэг хоосон."""
    assert is_valid_email("@") is False


# ============================================================
# password_strength — НЭГЖИЙН ТЕСТҮҮД
# ============================================================


@pytest.mark.parametrize(
    "pw",
    [
        "",          # Урт 0
        "a",         # Урт 1, зөвхөн үсэг
        "7",         # Урт 1, зөвхөн тоо
        "!",         # Урт 1, тусгай тэмдэгт
        "abcdefg",   # Урт 7, зөвхөн үсэг
        "1234567",   # Урт 7, зөвхөн тоо
        "!!!!!!!",   # Урт 7, тусгай тэмдэгт
        "abc1234",   # Урт 7, үсэг ба тоо
        "a1!!!!!",   # Урт 7, үсэг, тоо, тусгай тэмдэгт
    ],
)
def test_password_weak(pw):
    """8-аас богино нууц үг агуулгаас үл хамааран weak."""
    assert password_strength(pw) == "weak"


@pytest.mark.parametrize(
    "pw",
    [
        "abcdefgh",   # Урт 8, тоо байхгүй
        "ABCDEFGH",   # Урт 8, зөвхөн том үсэг
        "12345678",   # Урт 8, үсэг байхгүй
        "!!!!????",   # Урт 8, үсэг болон тоо байхгүй
        "a!!!!!!!",   # Урт 8, нэг үсэгтэй, тоогүй
        "1!!!!!!!",   # Урт 8, нэг тоотой, үсэггүй
        "abcdefghi",  # Урт 9, тоогүй
        "123456789",  # Урт 9, үсэггүй
        "!!!!!!!!!",  # Урт 9, үсэг болон тоо байхгүй
        "a" * 128,    # Урт 128, тоогүй
    ],
)
def test_password_medium(pw):
    """Урт >= 8 боловч тоо эсвэл үсэг дутуу бол medium."""
    assert password_strength(pw) == "medium"


@pytest.mark.parametrize(
    "pw",
    [
        "abcdefg1",           # Урт 8, нэг тоотой
        "1abcdefg",           # Урт 8, тоо эхэнд байрласан
        "A1234567",           # Урт 8, нэг том үсэгтэй
        "a1!!!!!!",           # Урт 8, яг нэг үсэг, нэг тоо
        "1!!!!!!A",           # Урт 8, тоо ба үсэг хоёр захад
        "abcdefg12",          # Урт 9, үсэг болон тоотой
        "a" + "!" * 126 + "1",  # Урт 128, нэг үсэг, нэг тоо
    ],
)
def test_password_strong(pw):
    """Урт >= 8 бөгөөд нэгээс доошгүй тоо, үсэгтэй бол strong."""
    assert password_strength(pw) == "strong"