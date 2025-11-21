from django.shortcuts import render
from .models import *
from django.http import HttpResponseRedirect, HttpResponseNotFound


def index(request):
    student = Students.objects.all()
    session = Sessions.objects.all()
    return render(request, "index.html", {"student": student, "session": session})


def create(request):

    # если запрос POST, сохраняем данные
    if request.method == "POST":
        students = Students()
        students.surname = request.POST.get("surname")
        students.name = request.POST.get("name")
        students.patronymic = request.POST.get("patronymic")
        students.gender = request.POST.get("gender")
        students.date_of_birth = request.POST.get("date_of_birth")
        students.group = request.POST.get("group")
        students.autobiography = request.POST.get("autobiography")
        students.save()
        return HttpResponseRedirect("/")
    # передаем данные в шаблон
    students = Students.objects.all()
    return render(request, "create.html", {"students": students})


def create_of_grade(request):

    # если запрос POST, сохраняем данные
    if request.method == "POST":
        session = Sessions()
        session.grade1 = request.POST.get("grade1")
        session.grade2 = request.POST.get("grade2")
        session.grade3 = request.POST.get("grade3")
        session.grade4 = request.POST.get("grade4")
        session.result = request.POST.get("result")
        session.save()
        return HttpResponseRedirect("/")
    # передаем данные в шаблон
    session = Sessions.objects.all()
    return render(request, "create.html", {"session": session})
