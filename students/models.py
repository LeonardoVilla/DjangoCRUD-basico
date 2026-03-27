from django.db import models


class Student(models.Model):
	name = models.CharField('Nome', max_length=120)
	enrollment = models.CharField('Matrícula', max_length=30, unique=True)
	email = models.EmailField('E-mail', unique=True)
	birth_date = models.DateField('Data de nascimento')
	active = models.BooleanField('Ativo', default=True)
	created_at = models.DateTimeField('Criado em', auto_now_add=True)
	updated_at = models.DateTimeField('Atualizado em', auto_now=True)

	class Meta:
		verbose_name = 'Aluno'
		verbose_name_plural = 'Alunos'
		ordering = ['name']

	def __str__(self):
		return f'{self.name} ({self.enrollment})'
