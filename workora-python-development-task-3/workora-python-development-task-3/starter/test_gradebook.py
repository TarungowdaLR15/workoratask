"""test_gradebook.py: unit tests for gradebook.py, with Python's own unittest module.

    python -m unittest -v

Two tests are written for you as examples. TODO 6: write at least five more, one idea per test. Good tests
check the edges (exactly 90, a mark of 101), the errors (assertRaises) and saving then loading.
"""
import tempfile
import unittest
from pathlib import Path

from gradebook import Course, GradeBook, Student, grade_for


class GradeTests(unittest.TestCase):

    def test_90_is_a_plus(self):
        self.assertEqual(grade_for(90), 'A+')

    def test_average_of_three(self):
        student = Student('R01', 'Test Student')
        for code, mark in [('DS', 80), ('DB', 90), ('OS', 85)]:
            student.add_mark(code, mark)
        self.assertEqual(student.average(), 85.0)

    def test_grade_boundaries(self):
        self.assertEqual(grade_for(89.99), 'A')
        self.assertEqual(grade_for(79.99), 'B')
        self.assertEqual(grade_for(40), 'E')

    def test_mark_of_101_is_rejected(self):
        student = Student('R02', 'Boundary Student')
        with self.assertRaises(ValueError):
            student.add_mark('DS', 101)
        self.assertEqual(student.marks, {})

    def test_later_mark_replaces_earlier_mark(self):
        student = Student('R03', 'Replace Student')
        student.add_mark('DB', 60)
        student.add_mark('DB', 75)
        self.assertEqual(student.marks['DB'], 75)

    def test_course_ignores_students_without_marks(self):
        course = Course('OS', 'Operating Systems')
        present = Student('R04', 'Present')
        absent = Student('R05', 'Absent')
        course.enrol(present)
        course.enrol(absent)
        course.add_mark('R04', 80)
        self.assertEqual(course.average(), 80.0)

    def test_duplicate_enrolment_is_rejected(self):
        course = Course('DM', 'Discrete Mathematics')
        course.enrol(Student('R06', 'One'))
        with self.assertRaises(ValueError):
            course.enrol(Student('R06', 'Duplicate'))

    def test_save_and_load_round_trip(self):
        book = GradeBook('Test Book')
        student = Student('R07', 'JSON Student')
        student.add_mark('DS', 88)
        book.add_student(student)
        course = Course('DS', 'Data Structures')
        course.enrol(student)
        book.add_course(course)

        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'gradebook.json'
            book.save(path)
            loaded = GradeBook.load(path)

        self.assertEqual(loaded.to_dict(), book.to_dict())


if __name__ == '__main__':
    unittest.main()
