from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from .models import Page
from .forms import PageForm

def index(request):
    return render(request, 'customer/index.html')

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('customer:login_view')
    else:
        form = UserCreationForm()
    return render(request, 'customer/login/register.html', {"form": form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('customer:create_page')
        return render(request, 'customer/login/login.html', {
            'error': 'Username or password incorrect.'
        })
    return render(request, 'customer/login/login.html')

def logout_view(request):
    logout(request)
    return redirect('customer:login_view')

def page_view(request, page_id, page_title):
    page = Page.objects.get(id=page_id, title=page_title)
    return render(request, 'customer/user_page/page.html', {'page': page}) 

@login_required
def create_page(request):
    if Page.objects.filter(owner=request.user).exists():
        return redirect('customer:edit_page')

    if request.method == 'POST':
        form = PageForm(request.POST, request.FILES)
        if form.is_valid():
            page = form.save(commit=False)
            page.owner = request.user
            page.save()
            return redirect('customer:page_view', page.id, page.title)
    else:
        form = PageForm()
    return render(request, 'customer/user_page/create.html', {'form': form})


@login_required
def edit_page(request):
    page = get_object_or_404(Page, owner=request.user)

    if request.method == 'POST':
        form = PageForm(request.POST, request.FILES, instance=page)
        if form.is_valid():
            form.save()
            return redirect('customer:page_view', page_id=form.instance.id, page_title=form.instance.title)
    else:
        form = PageForm(instance=page)
    return render(request, 'customer/user_page/edit.html', {'form': form, 'page': page})


