from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.contrib.auth import authenticate, login, logout
import json


# ✅ Login View
def login_view(request):
    if request.user.is_authenticated:
        return redirect('index')

    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('index')
        else:
            return render(request, 'login.html', {
                'error': 'Invalid username or password'
            })

    return render(request, 'login.html')


# ✅ Logout View
def logout_view(request):
    logout(request)
    return redirect('login')


# ✅ Dashboard / Home
@login_required
def index(request):
    query = request.GET.get('q')

    if query:
        students = Student.objects.filter(name__icontains=query)
    else:
        students = Student.objects.all()

    total_students = Student.objects.count()

    # 📊 Chart data by course
    course_data = Student.objects.values('course').annotate(count=Count('course'))

    courses = [item['course'] for item in course_data]
    counts = [item['count'] for item in course_data]

    return render(request, 'index.html', {
        'students': students,
        'total': total_students,
        'courses': json.dumps(courses),
        'counts': json.dumps(counts)
    })


# ✅ Add Student
@login_required
def add_student(request):
    if request.method == "POST":
        name = request.POST.get('name')
        age = request.POST.get('age')
        course = request.POST.get('course')

        Student.objects.create(
            name=name,
            age=age,
            course=course
        )

    return redirect('index')


# ✅ Delete Student
@login_required
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('index')


# ✅ Update Student
@login_required
def update_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.name = request.POST.get('name')
        student.age = request.POST.get('age')
        student.course = request.POST.get('course')
        student.save()
        return redirect('index')

    return render(request, 'update.html', {'student': student})