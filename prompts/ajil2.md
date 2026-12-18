# Ажил 2 — AI-аар нэгжийн тест бичүүлэх

- AI туслах: Web ChatGPT
- Загвар: 6.2 Sol High
- Огноо: 2026-12-18
- Туршилтуудыг тусдаа шинэ чатанд дарааллаар нь хийсэн.

## Туршилт 1 — Зөвхөн код

### Хавсаргасан файл: validators-code-only.py

```python
def is_valid_email(email):
    if "@" not in email:
        return False
    if email.endswith("@test.com"):
        return False
    return True


def password_strength(pw):
    if len(pw) < 8:
        return "weak"
    has_digit = any(c.isdigit() for c in pw)
    has_alpha = any(c.isalpha() for c in pw)
    if has_digit and has_alpha:
        return "strong"
    return "medium"
```

### Илгээсэн prompt

```text
Хавсаргасан Python файлын хэрэгжүүлэлтэд үндэслэн pytest нэгжийн тест бич. Жинхэнэ модуль нь validators.py бөгөөд тестийн файлд from validators import is_valid_email, password_strength гэж импортлоорой.

Зөвхөн өгөгдсөн кодын ажиглагдах зан төлөвийг баримтал. Хоёр функцийг тус тусад нь шалгахад эерэг, сөрөг, зааг утгын тохиолдлуудыг хамруул. Бодит хүний мэдээлэл ашиглахгүй. Тестийг pytest-ээр шууд ажиллуулж болох, бүрэн Python файл хэлбэрээр нэг кодын блокт өг. Хүлээгдэх үр дүнг кодоос үндэслэж, нэмэлт бизнесийн шаардлага бүү таамагла.
```

### AI-ийн хариулт

```python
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
```

## Туршилт 2 — Спецификаци болон код

### Хавсаргасан файл: validators.py

```python
"""
Лаб 14, Ажил 2-ын бай модуль.

СПЕЦИФИКАЦИ (бизнесийн шаардлага):
  is_valid_email(email):
    1. '@' тэмдэгт яг НЭГ байх ёстой.
    2. '@'-ийн ДАРААХ хэсэгт дор хаяж нэг '.' байх ёстой (домэйн: b.co г.м).
    3. '@'-ийн өмнөх хэсэг хоосон биш байх ёстой.
    4. test.com домэйныг (дотоод тестийн домэйн тул) хүлээж авахгүй.
    Бүгд биелвэл True, эс бөгөөс False.

  password_strength(pw):
    'weak'   — урт < 8
    'medium' — урт >= 8, гэхдээ тоо ЭСВЭЛ үсэг дутуу
    'strong' — урт >= 8, дор хаяж нэг тоо БА нэг үсэгтэй

АНХААР: Хэрэгжүүлэлт спецификациас зөрсөн байж болно —
AI-гаар тест бичүүлээд аль нь буруугаа олох нь таны ажил.
"""


def is_valid_email(email):
    if "@" not in email:
        return False
    if email.endswith("@test.com"):
        return False
    return True


def password_strength(pw):
    if len(pw) < 8:
        return "weak"
    has_digit = any(c.isdigit() for c in pw)
    has_alpha = any(c.isalpha() for c in pw)
    if has_digit and has_alpha:
        return "strong"
    return "medium"
```

### Илгээсэн prompt

```text
Хавсаргасан validators.py файлыг бүхэлд нь (docstring дахь бизнесийн спецификаци болон хэрэгжүүлэлттэй нь) уншаад pytest нэгжийн тест боловсруул. Код спецификациас зөрвөл тестийг СПЕЦИФИКАЦИЙН дагуу бич. is_valid_email болон password_strength функцийн шаардлага тус бүр, эерэг, сөрөг, зааг утга, edge-case-ийг хамруул. Хүлээгдэх үр дүнг одоогийн кодыг дагуулж өөрчлөхгүй, validators.py-г засахгүй.

from validators import is_valid_email, password_strength ашигласан, pytest tests_ai/ -v командаар шууд ажиллуулах бүрэн тестийн Python файлыг нэг кодын блокт өг. Тодорхойгүй шаардлага, жишээлбэл спецификацид хангалттай тодорхойлоогүй хэлбэрүүдэд дур мэдэн шинэ дүрэм нэмэлгүй, "ТОДРУУЛАХ АСУУЛТ" хэсэгт тусад нь бич. Илэрч болзошгүй зөрүүг тестээр илэрхийл. Бодит хүний мэдээлэл ашиглахгүй.
```

### AI-ийн хариулт

Хариултын тайлбарыг Copy, Python кодыг бүрэн Copy code товчоор хуулж хадгалсан.

Хавсаргасан `validators.py` файлын docstring дахь бизнесийн спецификаци болон хоёр функцийн хэрэгжүүлэлтийг бүрэн уншиж, **одоогийн хэрэгжүүлэлтэд бус, спецификацид тулгуурласан 44 тест** боловсрууллаа.

Доорх кодыг `tests_ai/test_validators.py` нэрээр хадгалаад, `validators.py` байрлах төслийн үндсэн хавтаснаас `pytest tests_ai/ -v` командаар ажиллуулна.

## **1. Pytest тестийн бүрэн код**

```python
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
```

## **2. Тестийн хамрах хүрээ**

| Шаардлага                     | Шалгасан нөхцөл                            |
| ----------------------------- | ------------------------------------------ |
| Email: яг нэг `@`             | 0, 1, 2 тэмдэгт                            |
| Email: домэйнд цэгтэй         | 0, 1, олон цэг, зөвхөн `@`-ийн өмнө цэгтэй |
| Email: өмнөх хэсэг хоосон биш | 0, 1, олон тэмдэгт                         |
| Email: `test.com` хориглох    | Хориглосон болон төстэй боловч өөр домэйн  |
| Password: `weak`              | 0, 1, 7 тэмдэгт                            |
| Password: `medium`            | 8, 9, 128 тэмдэгт, үсэг эсвэл тоо дутуу    |
| Password: `strong`            | 8, 9, 128 тэмдэгт, үсэг болон тоотой       |

## **3. Илэрсэн спецификацийн зөрүү**

Одоогийн `is_valid_email()` функц дараах долоон тестэд буруу үр дүн буцааж байна.

| Оролт           | Хүлээгдэх | Одоогийн | Зөрчил             |
| --------------- | --------- | -------- | ------------------ |
| `a@@b.example`  | `False`   | `True`   | Олон `@`           |
| `a@b@c.example` | `False`   | `True`   | Олон `@`           |
| `a@b`           | `False`   | `True`   | Домэйнд цэггүй     |
| `a.b@c`         | `False`   | `True`   | Цэг буруу хэсэгт   |
| `a@`            | `False`   | `True`   | Домэйн хоосон      |
| `@b.example`    | `False`   | `True`   | Өмнөх хэсэг хоосон |
| `@`             | `False`   | `True`   | Хоёр хэсэг хоосон  |

## **Хүлээгдэж буй тестийн үр дүн**

Нийт тест

# **44**

Passed

# **37**

Failed

# **7**

is_valid_email: 11 passed, 7 failedpassword_strength: 26 passed, 0 failed

Энэ орчинд `pytest` суулгагдаагүй учраас pytest командаар ажиллуулаагүй. Харин бүх 44 оролтыг хавсаргасан функцүүдэд шууд дамжуулж, дээрх үр дүнг баталгаажуулсан.

## **4. ТОДРУУЛАХ АСУУЛТ**

Дараах нөхцөлүүдийг бизнесийн спецификацид бүрэн тодорхойлоогүй тул дур мэдэн хүлээгдэх үр дүн тогтоож, тестэд оруулаагүй.

**is_valid_email:**

1. `a@TEST.COM` зэрэг том, жижиг үсгийн ялгаатай домэйныг хориглох уу?
2. `a@sub.test.com` зэрэг дэд домэйныг мөн хориглох уу?
3. `a@.`, `a@.com`, `a@b.`, `a@b..com` зэрэг домэйнд нэмэлт бүтцийн шаардлага тавих уу?
4. Email дотор зай, тусгай тэмдэгт болон Unicode тэмдэгт зөвшөөрөх үү?
5. Email-ийн уртад дээд хязгаар байх уу?
6. `None`, тоо зэрэг string биш оролтод `False` буцаах уу, эсвэл exception үүсгэх үү?

**password_strength:**

1. Монгол, Кирилл болон бусад Unicode үсгийг үсэг гэж тооцох уу?
2. Unicode тоон тэмдэгтүүдийг тоонд тооцох уу, эсвэл зөвхөн `0–9` цифрийг зөвшөөрөх үү?
3. Хоосон зайг нууц үгийн уртад оруулж тооцох уу?
4. `None` болон string биш оролтыг хэрхэн боловсруулах вэ?

**Дүгнэлт:** `validators.py` файлыг өөрчлөөгүй. Илэрсэн алдаатай нөхцөлүүдийг `skip` эсвэл `xfail` ашиглан нуухгүйгээр, спецификацид заасан хүлээгдэх үр дүнгээр нь шалгасан. Бүх тестэд зохиомол өгөгдөл ашигласан.