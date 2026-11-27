from aiogram.fsm.state import State, StatesGroup


class TeacherLogin(StatesGroup):
    login = State()
    password = State()


class AdminSchool(StatesGroup):
    name = State()


class AdminClass(StatesGroup):
    name = State()


class AdminStudent(StatesGroup):
    name = State()
    number = State()
    class_id = State()


class AdminTeacher(StatesGroup):
    full_name = State()
    login = State()
    password = State()


class AdminAssign(StatesGroup):
    teacher_id = State()


class TeacherDuty(StatesGroup):
    date = State()
    class_id = State()
    students = State()
    status = State()
    note = State()


class TeacherBehavior(StatesGroup):
    student_id = State()
    date = State()
    category = State()
    description = State()


class ParentLink(StatesGroup):
    class_id = State()
    number = State()
    confirm = State()


class AdminImport(StatesGroup):
    class_id = State()


class TeacherSettings(StatesGroup):
    password = State()
