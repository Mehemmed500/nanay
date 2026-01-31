from django.shortcuts import render

from django.shortcuts import render, get_object_or_404, redirect
from .models import Question

def index(request):
    questions = Question.objects.all()
    return render(request, 'polls/index.html', {'questions': questions})