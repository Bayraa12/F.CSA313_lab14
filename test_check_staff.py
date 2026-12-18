"""
Дүрэм бол КОД — тиймээс дүрмийг ч тестлэнэ (Лекц 8).
Хэмжүүр бүрд дор хаяж: нэг "зөрчил олох ёстой" тест, нэг "цэвэр мөрийг
зөрчил гэж тоолохгүй" тест бич (false positive-оос сэргийлнэ).

Ажиллуулах:  pytest -v
"""
from check_staff import (
    check_uniqueness, check_completeness, check_validity, check_consistency,
    check_accuracy, check_timeliness, k_anonymity,
)


def row(**kw):
    """Толины бүх дүрмийг хангасан ЦЭВЭР мөр. Шаардлагатай талбараа kw-ээр дар."""
    base = {
        "staff_id": "S10001", "lastname": "Бат", "firstname": "Болд",
        "unit_id": "U01", "unit_name": "Компьютерийн ухааны тэнхим",
        "job_title": "Багш", "education": "Магистр",
        "email": "bold.b@example.edu", "ext_phone": "1234", "room": "304",
        "hire_date": "2015-09-01", "updated_at": "2026-03-01",
    }
    base.update(kw)
    return base


def rows_of(*dicts):
    return [(n, d) for n, d in enumerate(dicts, start=2)]


def test_u1_exact_duplicate_is_found():
    rows = rows_of(row(), row())
    assert [n for n, _ in check_uniqueness(rows)] == [3]


def test_u1_clean_rows_have_no_duplicates():
    rows = rows_of(row(), row(staff_id="S10002", firstname="Сүх", email="sukh.b@example.edu"))
    assert check_uniqueness(rows) == []

def test_u2_conflicting_staff_id_is_found():
    rows = rows_of(row(), row(firstname="Сүх", email="sukh.b@example.edu"))
    assert check_uniqueness(rows) == [(3, "U2 staff_id өөр хүнд давхар олгогдсон")]


def test_u2_same_person_is_not_an_id_conflict():
    rows = rows_of(row(), row(email="other@example.edu"))
    assert check_uniqueness(rows) == []


def test_completeness_finds_required_and_optional_placeholders():
    rows = rows_of(row(email="", ext_phone="0", room="мэдээлэл байхгvй"))
    assert check_completeness(rows) == [
        (2, "C1 email шаардлагатай утга дутуу"),
        (2, "C2 ext_phone орлуулагч утга"),
        (2, "C2 room орлуулагч утга"),
    ]
    assert check_validity(rows) == []


def test_completeness_allows_unfilled_optional_fields():
    assert check_completeness(rows_of(row(ext_phone="", room=""))) == []


def test_completeness_recognizes_whitespace_and_literal_placeholders():
    rows = rows_of(row(firstname=" ", email="-", room="мэдээлэл байхгүй"))
    assert len(check_completeness(rows)) == 3


def test_validity_detects_wrong_formats_and_future_hire():
    rows = rows_of(row(
        staff_id="S123", email="a@example.edu; b@example.edu",
        ext_phone="123", room="12a", hire_date="2026-09-02", updated_at="2024-02-30",
    ))
    assert [reason.split()[0] for _, reason in check_validity(rows)] == [
        "V1", "V2", "V3", "V4", "V5", "V6"
    ]


def test_validity_accepts_clean_values_and_hire_date_at_as_of():
    rows = rows_of(row(ext_phone="0123", room="321а", hire_date="2026-09-01"))
    assert check_validity(rows) == []


def test_validity_rejects_non_iso_date_and_invalid_email():
    rows = rows_of(row(hire_date="2019/03/15", email="a@@example.edu"))
    assert {reason.split()[0] for _, reason in check_validity(rows)} == {"V2", "V5"}


def test_consistency_detects_homoglyph_spacing_and_categories():
    rows = rows_of(row(lastname="Эpдэнэ", firstname=" Болд", job_title="багш", education="MSc"))
    assert [reason.split()[0] for _, reason in check_consistency(rows)] == ["S1", "S2", "S3", "S4"]


def test_consistency_accepts_cyrillic_and_hyphenated_name():
    rows = rows_of(row(lastname="Өлзий-Үүр", firstname="Сүх", education="Доктор"))
    assert check_consistency(rows) == []


def test_accuracy_detects_unknown_unit_and_mismatched_name():
    units = {"U01": "Компьютерийн ухааны тэнхим"}
    rows = rows_of(row(unit_id="U99"), row(unit_name="Өөр нэгж"))
    assert check_accuracy(rows, units) == [
        (2, "A1 unit_id лавлахад байхгүй"),
        (3, "A2 unit_name лавлахтай зөрсөн"),
    ]


def test_accuracy_accepts_matching_reference():
    assert check_accuracy(rows_of(row()), {"U01": "Компьютерийн ухааны тэнхим"}) == []


def test_timeliness_detects_stale_record():
    rows = rows_of(row(updated_at="2024-08-31"))
    assert check_timeliness(rows) == [(2, "T1 updated_at 2024-09-01-ээс өмнөх")]


def test_timeliness_accepts_exact_boundary_and_newer():
    rows = rows_of(row(updated_at="2024-09-01"), row(updated_at="2024-09-02"))
    assert check_timeliness(rows) == []


def test_timeliness_does_not_count_invalid_date_again():
    rows = rows_of(row(updated_at="2024-02-30"))
    assert check_timeliness(rows) == []
    assert check_validity(rows) == [(2, "V6 updated_at формат эсвэл бодит бус огноо")]


def test_k_anonymity_finds_only_unique_quasi_identifier():
    rows = rows_of(row(), row(staff_id="S10002"), row(staff_id="S10003", job_title="Инженер"))
    assert k_anonymity(rows) == [4]

