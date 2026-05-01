from django.shortcuts import redirect, render, get_object_or_404
from django.http import JsonResponse
from frontend.models import *
from django.contrib.auth.models import User
 
 
def base(request):
    return render(request, 'base.html')
 
 
def nav(request):
    return render(request, 'nav.html')
 
 
def home(request):
    return render(request, 'home.html')
 
 
def mahsulotlar_view(request):
    q = request.GET.get('q', '').strip()
    mahsulotlar = Mahsulot.objects.all()
    if q:
        mahsulotlar = mahsulotlar.filter(nomi__icontains=q)
    return render(request, 'mahsulotlar.html', {
        'mahsulotlar': mahsulotlar,
        'qidiruv': q
    })
 
 
def qidiruv_api(request):
    q = request.GET.get('q', '').strip()
    if q:
        natijalar = Mahsulot.objects.filter(nomi__icontains=q).values('id', 'nomi')[:8]
    else:
        natijalar = []
    return JsonResponse(list(natijalar), safe=False)
 
 
def savatga_qoshish(request, mahsulot_id):
    if not request.session.session_key:
        request.session.create()
 
    mahsulot = Mahsulot.objects.get(id=mahsulot_id)
    savat_item, created = Savat.objects.get_or_create(
        mahsulot=mahsulot,
        session_key=request.session.session_key
    )
    if not created:
        savat_item.miqdor += 1
        savat_item.save()
 
    return redirect('savat')
 
 
def savat(request):
    if not request.session.session_key:
        request.session.create()
 
    savatlar = Savat.objects.filter(session_key=request.session.session_key)
    jami = sum(item.mahsulot.narx * item.miqdor for item in savatlar)
    return render(request, 'savat.html', {
        'savatlar': savatlar,
        'jami': jami
    })
 
 
def savatdan_ochirish(request, item_id):
    Savat.objects.filter(id=item_id).delete()
    return redirect('savat')
 
 
def mahsulot_detail(request, pk):
    mahsulot = get_object_or_404(Mahsulot, pk=pk)
    savat_qoshildi = request.session.pop('savat_qoshildi', False)
    return render(request, 'detail.html', {
        'mahsulot': mahsulot,
        'savat_qoshildi': savat_qoshildi,
    })
 
 
def savatga_qosh(request, pk):
    if request.method == 'POST':
        mahsulot = get_object_or_404(Mahsulot, pk=pk)
 
        if not request.session.session_key:
            request.session.create()
        session_key = request.session.session_key
 
        savat_item, created = Savat.objects.get_or_create(
            mahsulot=mahsulot,
            session_key=session_key,
        )
        if not created:
            savat_item.miqdor += 1
            savat_item.save()
 
        request.session['savat_qoshildi'] = True
        return redirect('mahsulot_detail', pk=pk)
 
    return redirect('home')