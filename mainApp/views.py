from django.shortcuts import render, redirect
from .models import ProgramForm
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required, user_passes_test
from django.http import HttpResponseForbidden

# ✅ Show Home Page and Handle Form
def home(request):
    images = ['g1.jpg', 'g2.jpg', 'g3.jpg', 'g4.jpg', 'g5.jpg', 'g6.jpg', 'g44.jpg']

    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        message = request.POST.get('message')

        print("Form submitted:", name, email, phone, message)

        ProgramForm.objects.create(
            name=name,
            email=email,
            phone=phone,
            message=message
        )
        messages.success(request, 'Thank you! Your form has been submitted.')
        return redirect('home')

    return render(request, 'index.html', {'images': images})


# ✅ Check if User is Admin (Staff)
def is_admin(user):
    return user.is_authenticated and user.is_staff


# ✅ Admin Login View
def admin_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_staff:
            login(request, user)
            return redirect('admin_dashboard')
        else:
            return render(request, 'adminlogin.html', {'error': 'Invalid credentials'})
    return render(request, 'adminlogin.html')


# ✅ Admin Dashboard (Only for Logged-In Staff)
@login_required(login_url='admin_login')  # Redirects if not logged in
@user_passes_test(is_admin, login_url='admin_login')  # Redirects if not staff
def admin_dashboard(request):
    if not request.user.is_staff:
        return HttpResponseForbidden("You are not authorized to view this page.")
    
    form_entries = ProgramForm.objects.all().order_by('-id')  
    return render(request, 'admin_dashboard.html', {'form_entries': form_entries})
