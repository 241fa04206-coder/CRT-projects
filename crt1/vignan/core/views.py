from django.shortcuts import render, redirect
from .models import Student

def homepage(request):
    students = Student.objects.all()
    return render(request, "home.html", {"students": students})


def student_create(request):

    if request.method == "POST":

        name = request.POST.get('name')
        rollnumber = request.POST.get('rollnumber')
        dept = request.POST.get('dept')
        mobileno = request.POST.get('mobileno')
        age = request.POST.get('age')

        # PRINT IN TERMINAL
        print("------ NEW STUDENT DATA ------")
        print("Name:", name)
        print("Roll Number:", rollnumber)
        print("Department:", dept)
        print("Mobile:", mobileno)
        print("Age:", age)
        print("-----------------------------")

        # SAVE TO DATABASE
        Student.objects.create(
            name=name,
            rollnumber=rollnumber,
            dept=dept,
            mobileno=mobileno,
            age=int(age)
        )

        return redirect('/')

    return render(request, "student_create.html")