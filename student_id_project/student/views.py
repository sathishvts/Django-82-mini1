from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .forms import StudentForm
from .models import Student



def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'students/student_form.html', {'form': form})

def student_list(request):
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {'students': students})



def student_create(request):
    """
    Renders the student creation form.
    """
    context = {
        'page_title': 'Upload Student Info',
        'form_message': 'Please fill out the student details below.'
    }
    
    return render(request, 'students/student_form.html', context)
