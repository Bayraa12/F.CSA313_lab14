#!/usr/bin/env python3
"""Synthetic хэрэглэгчийн CSV өгөгдлийн чанарыг шалгана."""

import argparse
import csv
import re
from pathlib import Path


FIELDS = ["name", "email", "age", "country", "role"]
EXPECTED_ROWS = 20
EMAIL_PATTERN = re.compile(r"[^@\s]+@(?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,}")


def check_data(path):
    issues = []
    emails = {}

    with path.open(encoding="utf-8-sig", newline="") as csv_file:
        reader = csv.DictReader(csv_file)
        if reader.fieldnames != FIELDS:
            return 0, ["Толгой мөрийн баганууд name,email,age,country,role байх ёстой."]

        rows = list(reader)

    if len(rows) != EXPECTED_ROWS:
        issues.append(f"Мөрийн тоо: {len(rows)}, хүлээгдэж буй тоо {EXPECTED_ROWS}.")

    for number, row in enumerate(rows, start=2):
        if None in row:
            issues.append(f"Мөр {number}: толгой мөрөөс илүү талбар байна.")

        for field in FIELDS:
            if not (row.get(field) or "").strip():
                issues.append(f"Мөр {number}: {field} талбар хоосон.")

        email = (row.get("email") or "").strip()
        if email:
            if not EMAIL_PATTERN.fullmatch(email):
                issues.append(f"Мөр {number}: email={email} — формат буруу.")
            emails.setdefault(email.casefold(), []).append(number)

        age_text = (row.get("age") or "").strip()
        if age_text:
            try:
                age = int(age_text)
            except ValueError:
                issues.append(f"Мөр {number}: age={age_text} — бүхэл тоо биш.")
            else:
                if not 0 < age < 120:
                    issues.append(f"Мөр {number}: age={age} — мужаас гадуур.")

    for email, numbers in emails.items():
        if len(numbers) > 1:
            row_list = ", ".join(str(number) for number in numbers)
            issues.append(f"Мөр {row_list}: {email} давхардсан.")

    return len(rows), issues


def main():
    parser = argparse.ArgumentParser(description="CSV хэрэглэгчийн өгөгдөл шалгах")
    parser.add_argument("csv_file", type=Path)
    args = parser.parse_args()

    try:
        total, issues = check_data(args.csv_file)
    except (OSError, UnicodeError, csv.Error) as error:
        print(f"Файл унших алдаа: {error}")
        return 2

    print(f"Файл: {args.csv_file}")
    print(f"Өгөгдлийн мөр: {total}")
    for issue in issues:
        print(issue)
    print(f"Нийт асуудал: {len(issues)}")
    return 1 if issues else 0


if __name__ == "__main__":
    raise SystemExit(main())
