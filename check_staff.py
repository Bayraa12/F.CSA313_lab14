#!/usr/bin/env python3
"""
Лаб 14, Ажил 5: өгөгдлийн чанарын дүрэмд суурилсан шалгалт.

Ажиллуулах:  python3 check_staff.py staff.csv units.csv
Спецификаци: DATA_DICTIONARY.md

Функц бүр [(мөрийн_дугаар, шалтгаан), ...] жагсаалт буцаана.
Шалтгаан нь богино дүрмийн код байна (жишээ: "U1" эсвэл "U1 яг ижил мөр").
Нэг мөр нэг хэмжүүрт хэд хэдэн шалтгаантай байж болно. ДҮГНЭЛТ хэсэгт мөрийг
нэг л удаа тоолно.

Зөвхөн Python стандарт сан хэрэглэхэд хангалттай (csv, re, datetime, collections).
"""
import csv
import re
import sys
from collections import Counter
from datetime import date

AS_OF = date(2026, 9, 1)


def load(path):
    """CSV-г [(мөрийн_дугаар, dict), ...] болгоно. Толгой = 1-р мөр."""
    with open(path, encoding="utf-8", newline="") as f:
        return [(n, r) for n, r in enumerate(csv.DictReader(f), start=2)]


REQUIRED_FIELDS = (
    "staff_id", "lastname", "firstname", "unit_id", "unit_name",
    "job_title", "education", "email", "hire_date", "updated_at",
)
OPTIONAL_FIELDS = ("ext_phone", "room")
PLACEHOLDERS = {"-", "0", "мэдээлэл байхгүй", "мэдээлэл байхгvй"}
JOB_TITLES = {
    "Профессор", "Дэд профессор", "Ахлах багш", "Багш",
    "Туслах багш", "Мэргэжилтэн", "Ахлах мэргэжилтэн",
    "Нягтлан бодогч", "Номын санч", "Инженер", "Менежер",
}
EDUCATION = {"Бакалавр", "Магистр", "Доктор"}
STALE_BEFORE = date(2024, 9, 1)


def is_missing(value):
    """Толинд заасан хоосон болон орлуулагч утгыг танина."""
    normalized = value.strip().casefold()
    return not normalized or normalized in PLACEHOLDERS


def parse_date(value):
    """Зөвхөн YYYY-MM-DD хэлбэртэй, календарийн бодит огноог зөвшөөрнө."""
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        return None


# ------------------------------------------------------------------ Uniqueness
def check_uniqueness(rows):
    found = []
    seen = set()
    identities = {}
    for n, r in rows:
        key = tuple(r.values())
        if key in seen:
            found.append((n, "U1 яг ижил мөр"))
        seen.add(key)

        staff_id = r["staff_id"]
        name = (r["lastname"], r["firstname"])
        if is_missing(staff_id) or any(is_missing(part) for part in name):
            continue
        previous = identities.setdefault(staff_id, name)
        if previous != name:
            found.append((n, "U2 staff_id өөр хүнд давхар олгогдсон"))
    return found


# ------------------------------------------------------------------ Completeness
def check_completeness(rows):
    found = []
    for n, r in rows:
        for field in REQUIRED_FIELDS:
            if is_missing(r[field]):
                found.append((n, f"C1 {field} шаардлагатай утга дутуу"))
        for field in OPTIONAL_FIELDS:
            # Сонголттой талбарын жинхэнэ хоосон утгыг зөвшөөрнө.
            # Харин утгагүй орлуулагч эсвэл дан зай оруулсан бол C2.
            if r[field] != "" and is_missing(r[field]):
                found.append((n, f"C2 {field} орлуулагч утга"))
    return found


# ------------------------------------------------------------------ Validity
def check_validity(rows):
    found = []
    patterns = (
        ("staff_id", r"S[0-9]{5}", "V1 staff_id формат"),
        ("email", r"[^@\s,;]+@(?:[A-Za-z0-9-]+\.)+[A-Za-z]+", "V2 email формат буюу нэгээс олон хаяг"),
        ("ext_phone", r"[0-9]{4}", "V3 ext_phone формат"),
        ("room", r"[0-9]{3}[а-яёөү]?", "V4 room формат"),
    )
    for n, r in rows:
        for field, pattern, reason in patterns:
            value = r[field]
            if not is_missing(value) and not re.fullmatch(pattern, value):
                found.append((n, reason))
        if not is_missing(r["hire_date"]):
            hired = parse_date(r["hire_date"])
            if hired is None or hired > AS_OF:
                found.append((n, "V5 hire_date формат эсвэл ирээдүйн огноо"))
        if not is_missing(r["updated_at"]) and parse_date(r["updated_at"]) is None:
            found.append((n, "V6 updated_at формат эсвэл бодит бус огноо"))
    return found


# ------------------------------------------------------------------ Consistency
def check_consistency(rows):
    found = []
    for n, r in rows:
        for field in ("lastname", "firstname"):
            value = r[field]
            if is_missing(value):
                continue
            letters = re.sub(r"\s+", "", value)
            if not re.fullmatch(r"[А-Яа-яЁёӨөҮү-]+", letters):
                found.append((n, f"S1 {field} кирилл бус тэмдэгт"))
            if re.search(r"\s", value):
                found.append((n, f"S2 {field} илүү зай"))
        if not is_missing(r["job_title"]) and r["job_title"] not in JOB_TITLES:
            found.append((n, "S3 job_title стандарт ангилал биш"))
        if not is_missing(r["education"]) and r["education"] not in EDUCATION:
            found.append((n, "S4 education стандарт ангилал биш"))
    return found


# ------------------------------------------------------------------ Accuracy
def check_accuracy(rows, units):
    found = []
    for n, r in rows:
        unit_id = r["unit_id"]
        name = r["unit_name"]
        if is_missing(unit_id):
            continue
        if unit_id not in units:
            found.append((n, "A1 unit_id лавлахад байхгүй"))
        elif not is_missing(name) and name != units[unit_id]:
            found.append((n, "A2 unit_name лавлахтай зөрсөн"))
    return found


# ------------------------------------------------------------------ Timeliness
def check_timeliness(rows):
    found = []
    for n, r in rows:
        updated = parse_date(r["updated_at"])
        if updated is not None and updated < STALE_BEFORE:
            found.append((n, "T1 updated_at 2024-09-01-ээс өмнөх"))
    return found


# ------------------------------------------------------------------ De-identification
def k_anonymity(rows, qi=("unit_id", "job_title", "education")):
    """Хагас таниулагчийн хослол нь ганцаар таарах мөрийн дугаарууд."""
    keys = [(n, tuple(r[field] for field in qi)) for n, r in rows]
    counts = Counter(key for _, key in keys)
    return [n for n, key in keys if counts[key] == 1]


# ======================================================== өөрчлөх шаардлагагүй
DIMENSIONS = [
    ("Uniqueness", check_uniqueness), ("Completeness", check_completeness),
    ("Validity", check_validity), ("Consistency", check_consistency),
    ("Accuracy", check_accuracy), ("Timeliness", check_timeliness),
]


def run(staff_path, units_path):
    rows = load(staff_path)
    units = {r["unit_id"]: r["unit_name"] for _, r in load(units_path)}
    total, summary = len(rows), {}
    for dim, fn in DIMENSIONS:
        found = fn(rows, units) if dim == "Accuracy" else fn(rows)
        print(f"\n== {dim} ==")
        for n, why in found:
            print(f"  Мөр {n}: {why}")
        summary[dim] = len({n for n, _ in found})
    print(f"\nДҮГНЭЛТ (нийт {total} мөр)")
    print(f"{'Хэмжүүр':<14}{'Зөрчилтэй мөр':>15}{'Оноо':>9}")
    for dim, _ in DIMENSIONS:
        b = summary[dim]
        print(f"{dim:<14}{b:>15}{100 * (total - b) / total:>8.1f}%")
    print(f"\nk-anonymity (unit_id, job_title, education): ганц таарах (k=1) мөр — {len(k_anonymity(rows))}")
    return summary


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Хэрэглээ: python3 check_staff.py staff.csv units.csv")
    run(sys.argv[1], sys.argv[2])
