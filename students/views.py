from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.shortcuts import redirect, render

from students.forms import StudentForm
from students.services.student_service import StudentService


@login_required
@permission_required('students.view_student', raise_exception=True)
def student_list(request):
	students = StudentService.list_students()
	return render(request, 'students/student_list.html', {'students': students})


@login_required
@permission_required('students.view_student', raise_exception=True)
def student_detail(request, pk):
	student = StudentService.get_student(pk)
	return render(request, 'students/student_detail.html', {'student': student})


@login_required
@permission_required('students.add_student', raise_exception=True)
def student_create(request):
	if request.method == 'POST':
		form = StudentForm(request.POST)
		if form.is_valid():
			StudentService.create_student(form)
			messages.success(request, 'Aluno cadastrado com sucesso.')
			return redirect('students:list')
	else:
		form = StudentForm()

	return render(request, 'students/student_form.html', {'form': form, 'title': 'Novo aluno'})


@login_required
@permission_required('students.change_student', raise_exception=True)
def student_update(request, pk):
	student = StudentService.get_student(pk)
	if request.method == 'POST':
		form = StudentForm(request.POST, instance=student)
		if form.is_valid():
			StudentService.update_student(form)
			messages.success(request, 'Aluno atualizado com sucesso.')
			return redirect('students:detail', pk=student.pk)
	else:
		form = StudentForm(instance=student)

	return render(request, 'students/student_form.html', {'form': form, 'title': 'Editar aluno'})


@login_required
@permission_required('students.delete_student', raise_exception=True)
def student_delete(request, pk):
	student = StudentService.get_student(pk)
	if request.method == 'POST':
		StudentService.delete_student(student)
		messages.success(request, 'Aluno removido com sucesso.')
		return redirect('students:list')

	return render(request, 'students/student_confirm_delete.html', {'student': student})
