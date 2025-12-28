from django.shortcuts import render
from .models import StudentProfile
from datetime import date
def index(request):

    return render(request, 'pages/index.html')

def about(request):
    student = StudentProfile.objects.first()
    return render(request, 'pages/about.html', {'student': student})

