from django.shortcuts import render, redirect
from django.http import HttpResponse

# These are dummy views to satisfy urls.py requirements from Partie 4.3 
# before they are officially created in Partie 6.

def student_list(request):
    return HttpResponse("Student List")

def add_student(request):
    return HttpResponse("Add Student")
