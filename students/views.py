from django.shortcuts import render, redirect
from django.shortcuts import get_object_or_404
from django.core.paginator import Paginator
from .models import Student
from .forms import StudentForm

def home(request):
    return render(request, 'home.html', {'owner': 'Victoria Caparros'})
def about(request):
    return render(request, 'about.html')
def student_list(request):
    q = request.GET.get('q', '')
    students = Student.objects.all()
    if q:
        students = students.filter(name__icontains=q)
    paginator = Paginator(students, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'students/list.html', {
        'page_obj': page_obj,
        'q': q,
    })

def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'students/form.html', {'form': form})
def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'students/form.html', {'form': form})
from django.shortcuts import render, get_object_or_404, redirect
from .models import Student

def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    
    if request.method == 'POST':
        student.delete()
        return redirect('student_list')
    
    return render(request, 'students/confirm_delete.html', {'student': student})
