from django.shortcuts import get_object_or_404

from students.models import Student


class StudentService:
    @staticmethod
    def list_students():
        return Student.objects.all()

    @staticmethod
    def get_student(student_id: int) -> Student:
        return get_object_or_404(Student, pk=student_id)

    @staticmethod
    def create_student(form):
        return form.save()

    @staticmethod
    def update_student(form):
        return form.save()

    @staticmethod
    def delete_student(student: Student):
        student.delete()
