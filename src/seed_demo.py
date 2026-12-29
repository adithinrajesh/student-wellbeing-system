"""
Populate an empty database with fictional demo data so the dashboards have something to show.

Usage (from the repository root):
    python -m src.seed_demo
"""
import random
from datetime import date, timedelta

from . import models
from .database import DB_PATH, get_connection, init_db

COURSES = [
    ("BSc Computer Science", "Computing"),
    ("BSc Data Science", "Computing"),
    ("BSc Psychology", "Social Sciences"),
    ("BA Business Management", "Business"),
]
FIRST_NAMES = ["Aisha", "Ben", "Chloe", "Daniel", "Emma", "Farhan",
               "Grace", "Harry", "Isla", "Jamal", "Katie", "Liam"]
LAST_NAMES = ["Ahmed", "Brown", "Chen", "Davies", "Evans", "Fraser",
              "Green", "Hughes", "Iqbal", "Jones", "Khan", "Lewis"]
MOODS = ["Great", "Good", "Okay", "Tired", "Anxious", "Overwhelmed"]
COURSEWORK = [("Coursework 1", 14), ("Coursework 2", 35), ("Group Project", 49)]
WEEKS = 8
TERM_START = date(2025, 9, 22)


def database_is_empty() -> bool:
    conn = get_connection()
    try:
        return conn.execute("SELECT COUNT(*) AS n FROM students").fetchone()["n"] == 0
    finally:
        conn.close()


def seed(rng: random.Random) -> int:
    course_ids = [models.create_course(name, dept) for name, dept in COURSES]

    for i, (first, last) in enumerate(zip(FIRST_NAMES, LAST_NAMES)):
        student_id = models.create_student(
            first, last, f"{first.lower()}.{last.lower()}@student.example.ac.uk",
            course_id=course_ids[i % len(course_ids)], year_of_study=1 + i % 3,
        )
        # Every fourth student shows a pattern of rising stress and falling engagement
        struggling = i % 4 == 0

        for week in range(1, WEEKS + 1):
            if struggling:
                stress = min(5, 2 + week // 2 + rng.randint(0, 1))
                sleep = round(rng.uniform(4.0, 6.0), 1)
                attend_chance = 0.55
            else:
                stress = rng.randint(1, 3)
                sleep = round(rng.uniform(6.0, 8.5), 1)
                attend_chance = 0.9
            mood = MOODS[min(len(MOODS) - 1, stress + rng.randint(-1, 1))]
            models.add_wellbeing_survey(student_id, week, stress, sleep, mood)

            for day in (0, 2):  # two classes a week
                class_date = TERM_START + timedelta(weeks=week - 1, days=day)
                models.add_attendance_record(
                    student_id, class_date.isoformat(), int(rng.random() < attend_chance)
                )

        for name, offset in COURSEWORK:
            deadline = TERM_START + timedelta(days=offset)
            if struggling and rng.random() < 0.5:
                late_by = rng.randint(1, 4)
                submitted = deadline + timedelta(days=late_by)
                models.add_submission_record(
                    student_id, name, deadline.isoformat(), submitted.isoformat(), 0
                )
            else:
                submitted = deadline - timedelta(days=rng.randint(0, 3))
                models.add_submission_record(
                    student_id, name, deadline.isoformat(), submitted.isoformat(), 1
                )

    return len(FIRST_NAMES)


def main() -> None:
    init_db()
    if not database_is_empty():
        print(f"{DB_PATH} already contains students; leaving it unchanged.")
        return
    count = seed(random.Random(42))
    print(f"Added {len(COURSES)} courses and {count} students with {WEEKS} weeks of data to {DB_PATH}")


if __name__ == "__main__":
    main()
