from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required

from Todo_list.models import Task


def home(request):
    return render(request, "home.html")


def task(request):
    tasks = Task.objects.all()
    return render(request, "task/task.html", {"tasks": tasks})


def task_detail(request, pk):
    task = get_object_or_404(Task, id=pk)
    return render(request, "task/task_detail.html", {"task": task})


@login_required
def task_create(request):
    if request.method == "POST":
        title = request.POST['title']
        description = request.POST['description']

        Task.objects.create(
            title=title,
            description=description,
            user=request.user
        )

        return redirect('task')

    return render(request, "task/task_create.html")


@login_required
def task_edit(request, pk):
    task = get_object_or_404(Task, id=pk)

    if request.method == "POST":
        task.title = request.POST['title']
        task.description = request.POST['description']
        task.completed = 'completed' in request.POST
        task.save()

        return redirect('task_detail', pk=task.id)

    return render(request, "task/task_edit.html", {"task": task})


@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, id=pk)
    task.delete()
    return redirect('task')


def register(request):
    return render(request, "register.html")