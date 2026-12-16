from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from django.views import View
from .models import Task
from .forms import TaskForm
from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import TaskSerializer
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator

# Create your views here.

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('task_list')
    else:
        form = UserCreationForm()

    return render(request, 'workspace/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            login(request, form.get_user())
            return redirect('task_list')
    else:
        form = AuthenticationForm()

    return render(request, 'workspace/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('login')

def home(request):
    return HttpResponse("Welcome to WorkSphere!")

@login_required(login_url='login')
def dashboard(request):
    return render(request, 'workspace/dashboard.html')
@login_required(login_url='login')
def create_task(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)

        if form.is_valid():
            task = form.save(commit=False)
            task.owner = request.user
            task.save()
            return redirect('task_list')

    else:
        form = TaskForm()

    return render(request, 'workspace/create_task.html', {'form': form})
@method_decorator(login_required(login_url='login'), name='dispatch')
class TaskListView(View):
    def get(self, request):
        tasks=Task.objects.filter(owner=request.user)
        return render(request, 'workspace/task_list.html', {'tasks':tasks})
    def post(self, request):
        return HttpResponse("Task list POST request received!")
@login_required(login_url='login')
def task_detail(request, task_id):
    task = get_object_or_404(Task, id=task_id, owner=request.user)

    return render(request, 'workspace/task_detail.html', {'task': task})   
@login_required(login_url='login')
def update_task(request, task_id):
    task = get_object_or_404(Task, id=task_id, owner=request.user)

    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)

        if form.is_valid():
            form.save()
            return redirect('task_list')

    else:
        form = TaskForm(instance=task)

    return render(request, 'workspace/update_task.html', {'form': form})
@login_required(login_url='login')
def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id, owner=request.user)

    if request.method == 'POST':
        task.delete()
        return redirect('task_list')

    return render(request, 'workspace/delete_task.html', {'task': task})
class TaskListAPIView(APIView):
    permission_classes=[IsAuthenticated]

    def get(self, request):
        tasks = Task.objects.filter(owner=request.user)
        serializer = TaskSerializer(tasks, many=True)
        return Response(serializer.data)
    def post(self, request):
        serializer = TaskSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save(owner=request.user)
            return Response(serializer.data, status=201)

        return Response(serializer.errors, status=400)
class TaskDetailAPIView(APIView):
    permission_classes=[IsAuthenticated]

    def get(self, request, task_id):
        task = get_object_or_404(Task, id=task_id, owner=request.user)
        serializer = TaskSerializer(task)
        return Response(serializer.data)

    def put(self, request, task_id):
        task = get_object_or_404(Task, id=task_id, owner=request.user)
        serializer = TaskSerializer(task, data=request.data)

        if serializer.is_valid():
            serializer.save(owner=request.user)
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    def patch(self, request, task_id):
        task = get_object_or_404(Task, id=task_id, owner=request.user)
        serializer = TaskSerializer(
            task, data=request.data, partial=True
        )

        if serializer.is_valid():
            serializer.save(owner=request.user)
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    def delete(self, request, task_id):
        task = get_object_or_404(Task, id=task_id, owner=request.user)
        task.delete()
        return Response(status=204)
