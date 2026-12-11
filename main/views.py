from django.shortcuts import render, redirect, get_list_or_404
from .models import Student


def student_list(request):
    students=Student.objects.all()
    return render(request, 'list.html', {'student': students})

def create_student(request):
    if request.method=='POST':
        Student.objects.create(
            first_name=request.POST.get('first_name'),
            last_name=request.POST.get('last_name'),
            age=request.POST.get('age'),
            phone=request.POST.get('phone')
        )
        return redirect('student_list')
    elif request.method=='GET':
        return render(request, 'create.html')

def update_student(request,pk):
    students=get_list_or_404(Student, pk=pk)
    if request.method=='POST':
        students.first_name=request.POST.get('first_name'),
        students.last_name=request.POST.get('last_name'),
        students.age=request.POST.get('age'),
        students.phone=request.POST.get('phone'),
        students.save()
        return redirect('student_list')
    return render(request, 'update.html', {'student': students})



def delete_student(request,pk):
    students=get_list_or_404(Student, pk=pk)
    if request.method=='POST':
        students.delete()
        return redirect('student_list')
    return render(request, 'delete.html', {'student': students})
          