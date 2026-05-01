from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User


def royxatdan_otish(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name', '')
        last_name  = request.POST.get('last_name', '')
        phone      = request.POST.get('phone', '')
        password1  = request.POST.get('password1', '')
        password2  = request.POST.get('password2', '')

        if password1 != password2:
            return render(request, 'royxat.html', {'xato': "Parollar mos kelmadi"})

        if User.objects.filter(username=phone).exists():
            return render(request, 'royxat.html', {'xato': "Bu telefon raqam allaqachon ro'yxatdan o'tgan"})

        user = User.objects.create_user(
            username=phone,
            first_name=first_name,
            last_name=last_name,
            password=password1,
        )
        login(request, user)
        return redirect('home')

    return render(request, 'royxat.html')


def kirish(request):
    if request.method == 'POST':
        phone = request.POST.get('phone', '')
        parol = request.POST.get('parol', '')
        user  = authenticate(request, username=phone, password=parol)
        if user:
            login(request, user)
            return redirect('home')
        return render(request, 'kirish.html', {'xato': "Telefon yoki parol noto'g'ri"})
    return render(request, 'kirish.html')


def chiqish(request):
    logout(request)
    return redirect('kirish')