import asyncio
import csv
from pathlib import Path

from sqlalchemy import select

from database import async_session_maker, init_db
from models import Class, School, Student


async def main():
    await init_db()
    csv_path = Path(__file__).parent / "data" / "7-B_oquvchilar.csv"

    async with async_session_maker() as session:
        school = (await session.execute(select(School).order_by(School.id))).scalar_one_or_none()
        if school is None:
            school = School(name="Maktab")
            session.add(school)
            await session.flush()

        class_name = "7-Б"
        cls = await session.scalar(
            select(Class).where(Class.school_id == school.id, Class.name.in_([class_name, "7-B"]))
        )
        if cls is None:
            cls = Class(name=class_name, school_id=school.id)
            session.add(cls)
            await session.flush()

        imported = 0
        updated = 0
        with csv_path.open("r", encoding="utf-8-sig", newline="") as file:
            for row in csv.DictReader(file):
                number = int(row["number"])
                full_name = row["full_name"].strip()

                student = await session.scalar(
                    select(Student).where(
                        Student.class_id == cls.id,
                        Student.list_number == number,
                    )
                )
                if student:
                    if not student.is_active or student.full_name != full_name:
                        student.full_name = full_name
                        student.is_active = True
                        updated += 1
                else:
                    session.add(Student(full_name=full_name, list_number=number, class_id=cls.id))
                    imported += 1

        await session.commit()
        print(f"7-Б sinfi tayyor. {imported} ta qo‘shildi, {updated} ta yangilandi.")


if __name__ == "__main__":
    asyncio.run(main())
