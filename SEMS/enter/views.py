from django.shortcuts import render

# Create your views here.

def home(request):
    return render(request, 'home.html', {})

def student(request):
    return render(request, 'student.html', {})

def faculty(request):
    return render(request, 'faculty.html', {})

def guest(request):
    return render(request, 'guest.html', {})
def manual(request):
    return render(request, 'manual.html', {})
def styles(request):
    return render(request, 'styles.css', content_type='text/css')