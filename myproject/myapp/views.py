from django.shortcuts import render,redirect,get_object_or_404
# Create your views here.
from .models import Course,Student

def index(request):

    return render(request,'index.html')

def view_courses(request):
    a=Course.objects.all()

    return render(request,'view_courses.html', {'a':a})

def add_courses(request):

    if request.method == 'POST':
        course_name=request.POST['course_name']
        course_code=request.POST['course_code']
        course_duration=request.POST['course_duration']
        obj=Course.objects.create(course_name=course_name,course_code=course_code,duration=course_duration)
        obj.save()
        return redirect('view_courses')

    return render(request,'add_courses.html')


def edit_courses(request,id):
    obj=Course.objects.get(id=id)

    if request.method == 'POST':
        course_name=request.POST['course_name']
        course_code=request.POST['course_code']
        course_duration=request.POST['course_duration']
        obj.course_name=course_name
        obj.course_code=course_code
        obj.duration=course_duration
        obj.save()
        return redirect('view_courses')

    return render(request,'edit_courses.html', {'objj':obj})


def delete_course(request,id):
    obj=get_object_or_404(Course,id=id)
    obj.delete()
    return redirect('view_courses')







def student_details(request):
    a=Student.objects.all()
    c=Course.objects.all()
    print('ok')
    if request.method == 'GET':
        
        print('ok')
        q=request.GET.get('q','')

        print(q)
        
    return render(request,'student_details.html',{'a':a,'c':c})


def add_student(request):
    obj=Course.objects.all()
    # if request.method == 'POST':
    #     std_name=request.POST['student_name']
    #     std_rollno=request.POST['roll_no']
    #     std_email=request.POST['email']
    #     c_name=request.POST['c_name']

    

    #     obj1.save()
    #     return redirect(student_details)

    return render(request,'add_student.html',{'obj':obj})

def delete_student(request,id):

    Student.objects.get(id=id).delete()
    return redirect('student_details')

def edit_student(request,id):
    obj=Student.objects.get(id=id)
    if request.method == 'POST':
        std_name=request.POST['student_name']
        std_rollno=request.POST['roll_no']
        std_email=request.POST['email']

        obj.student_name=std_name
        obj.roll_no=std_rollno
        obj.email=std_email


        obj.save()
        return redirect('student_details')

    return render(request,'edit_student.html', {'obj':obj})