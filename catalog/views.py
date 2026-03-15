from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Medicine



def home(request):
    return render(request, 'catalog/home.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password')

    return render(request, 'catalog/login.html')


def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        p1 = request.POST.get('password1')
        p2 = request.POST.get('password2')

        if p1 != p2:
            messages.error(request, 'Passwords do not match')
        elif User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
        else:
            User.objects.create_user(
                username=username,
                email=email,
                password=p1
            )
            return redirect('login')

    return render(request, 'catalog/register.html')


@login_required(login_url='login')
def dashboard(request):
    return render(request, 'catalog/dashboard.html')


def logout_view(request):
    logout(request)
    return redirect('login')

def dashboard(request):
    medicines = Medicine.objects.all()
    return render(request, 'catalog/dashboard.html', {
        'medicines': medicines
    })

from django.shortcuts import render, redirect, get_object_or_404
from .models import Medicine

def medicines_list(request):
    medicines = Medicine.objects.all()
    return render(request, 'catalog/medicines.html', {
        'medicines': medicines
    })

def medicine_detail(request, id):
    medicine = get_object_or_404(Medicine, id=id)
    return render(request, 'catalog/medicine_detail.html', {
        'medicine': medicine
    })


from .models import Herb

def herb_list(request):
    herbs = Herb.objects.all()
    return render(request, 'catalog/herb_list.html', {'herbs': herbs})


def herb_detail(request, id):
    herb = Herb.objects.get(id=id)
    return render(request, 'catalog/herb_detail.html', {'herb': herb})


def ayurvedic_knowledge(request):
    return render(request, 'catalog/ayurvedic_knowledge_page.html', {'page': 1})

def ayurvedic_knowledge_page(request, page):
    return render(request, 'catalog/ayurvedic_knowledge_page.html', {'page': page})

def research(request, page=1):
    return render(request, 'catalog/research.html', {'page': page})