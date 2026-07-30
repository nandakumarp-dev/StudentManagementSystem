from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db import IntegrityError
from .models import Student
from .forms import StudentForm

def student_list(request):
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {'students': students})

def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            try:
                form.save()
                messages.success(request, 'Student added successfully!')
                return redirect('student_list')
            except IntegrityError:
                messages.error(request, 'An error occurred while saving the student.')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = StudentForm()
    
    return render(request, 'students/student_form.html', {
        'form': form,
        'title': 'Add New Student',
        'submit_text': 'Add Student'
    })

def edit_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            try:
                form.save()
                messages.success(request, 'Student updated successfully!')
                return redirect('student_list')
            except IntegrityError:
                messages.error(request, 'An error occurred while updating the student.')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = StudentForm(instance=student)
    
    return render(request, 'students/student_form.html', {
        'form': form,
        'title': 'Edit Student',
        'submit_text': 'Update Student',
        'student': student
    })

def delete_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    
    if request.method == 'POST':
        try:
            student.delete()
            messages.success(request, 'Student deleted successfully!')
        except:
            messages.error(request, 'An error occurred while deleting the student.')
        return redirect('student_list')
    
    return render(request, 'students/student_list.html', {
        'students': Student.objects.all(),
        'confirm_delete': True,
        'student_to_delete': student
    })