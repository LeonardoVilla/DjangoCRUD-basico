from django import forms

from students.models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'enrollment', 'email', 'birth_date', 'active']
        widgets = {
            'birth_date': forms.DateInput(attrs={'type': 'date'}),
        }
