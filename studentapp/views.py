from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.core.paginator import Paginator
from .models import Student

@login_required
def home(request):
    search = request.GET.get('search', '')

    if search:
        student_list = Student.objects.filter(name__icontains=search)
    else:
        student_list = Student.objects.all()

    paginator = Paginator(student_list, 20)   # 20 students per page
    page_number = request.GET.get('page')
    students = paginator.get_page(page_number)

    return render(request, 'home.html', {
        'students': students,
        'search': search
    })


@login_required
def add_student(request):
    if request.method == "POST":
        name = request.POST['name']
        age = request.POST['age']
        course = request.POST['course']
        photo = request.FILES.get('photo')   # optional photo upload

        Student.objects.create(
            name=name,
            age=age,
            course=course,
            photo=photo
        )

        return redirect('/')

    return render(request, 'add.html')


@login_required
def edit_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.name = request.POST['name']
        student.age = request.POST['age']
        student.course = request.POST['course']

        # update photo only if a new one is uploaded
        if request.FILES.get('photo'):
            student.photo = request.FILES.get('photo')

        student.save()
        return redirect('/')

    return render(request, 'edit.html', {'student': student})


@login_required
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('/')


def login_user(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('/')
        else:
            return render(request, "login.html", {
                "error": "Invalid username or password"
            })

    return render(request, "login.html")


def logout_user(request):
    logout(request)
    return redirect('/login/')
