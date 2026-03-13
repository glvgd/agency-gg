from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Sum, Count, Q
from django.contrib import messages
from django.contrib.auth import login, logout, authenticate, update_session_auth_hash
from . import models
from . import forms
from datetime import datetime


def contacts_page(request):
    if request.method == 'POST':
        form = forms.FeedbackForm(request.POST)
        if form.is_valid():
            feedback = form.save()
            return redirect('contacts')
    else:
        form = forms.FeedbackForm()
    context = {
        'title': 'Контакты',
        'form': form,
    }
    return render(request, 'contacts_page.html', context)

def index(request):
    posts = models.Posts.objects.all()
    properties = models.Property.objects.filter(status__in=['for_sale', 'for_rent'])[:6]
    context = {
        'title': 'Главная страница',
        'posts': posts,
        'properties': properties,
    }
    return render(request, 'index.html', context)

@staff_member_required
def post_del(request, id):
    post = get_object_or_404(models.Posts, id=id)
    post.delete()
    return redirect('index')

@login_required
def edit_profile(request):
    if request.method == 'POST':
        form = forms.ProfileEditForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            return redirect('profile')
        else:
            messages.error('Исправьте ошибки в форме')
    else:
        form = forms.ProfileEditForm(instance=request.user)
    context = {
        'form': form,
        'user': request.user,
    }
    return render(request, 'auth/profile_edit.html', context)
          

def post_detail(request, id):
    post = get_object_or_404(models.Posts, id=id)
    context = {
        'post': post,
        'title': 'Детали новости',
    }
    return render(request, 'post_detail.html', context)

def about_us(request):
    members = models.Team.objects.all()
    context = {
        'title': 'О нас',
        'members': members,
    } 
    return render(request, 'about_us.html', context)

def property_list(request):
    property_type = request.GET.get('type', '')
    status = request.GET.get('status', '')
    min_price = request.GET.get('min_price', '')
    max_price = request.GET.get('max_price', '')
    rooms = request.GET.get('rooms', '')
    
    properties = models.Property.objects.filter(status__in=['for_sale', 'for_rent'])
    
    if property_type:
        properties = properties.filter(property_type=property_type)
    if status:
        properties = properties.filter(status=status)
    if min_price:
        properties = properties.filter(price__gte=min_price)
    if max_price:
        properties = properties.filter(price__lte=max_price)
    if rooms:
        properties = properties.filter(rooms=rooms)
    
    context = {
        'title': 'Каталог недвижимости',
        'properties': properties,
        'property_types': models.Property.PROPERTY_TYPES,
    }
    return render(request, 'catalog/property_list.html', context)

def property_detail(request, property_id):
    property = get_object_or_404(models.Property, id=property_id)
    
    if request.method == 'POST' and 'schedule_viewing' in request.POST:
        viewing_form = forms.PropertyViewingForm(request.POST)
        if viewing_form.is_valid():
            viewing = viewing_form.save(commit=False)
            viewing.property = property
            viewing.save()
            messages.success(request, 'Заявка на осмотр успешно отправлена!')
            return redirect('property_detail', property_id=property.id)
    else:
        viewing_form = forms.PropertyViewingForm(initial={'property': property})
    
    inspections = property.inspections.all().order_by('-inspection_date')
    
    context = {
        'title': property.title,
        'property': property,
        'viewing_form': viewing_form,
        'inspections': inspections,
    }
    return render(request, 'catalog/property_detail.html', context)

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        
        if user:
            login(request, user)
            return redirect('profile')
    return render(request, 'auth/login.html', {'title': 'Авторизация'})

def register_view(request):
    if request.method == 'POST':
        form = forms.RegisterForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('profile')
        else:
            print(form.errors)
    else:
        form = forms.RegisterForm()
    context = {
        'form': form,
        'title': 'Регистрация',
    }
    return render(request, 'auth/register.html', context)

def contacts(request):   
    context = {
        'title': 'Контакты',
    }
    return render(request, 'contacts_page.html', context)

@login_required
def profile(request):
    feedback = models.FeedBack.objects.all()
    context = {
        'user': request.user,
        'title': 'Профиль',
        'feedback': feedback,
    }
    return render(request, 'auth/profile.html', context)

@staff_member_required
def delete_message(request, id):
    message = get_object_or_404(models.FeedBack, id=id)
    message.delete()
    return redirect('profile')


@login_required
def logout_view(request):
    logout(request)
    return redirect('index')

@login_required
def owner_list(request):
    owners = models.Owner.objects.all()
    context = {
        'title': 'Собственники',
        'owners': owners,
    }
    return render(request, 'catalog/owner_list.html', context)

@login_required
def owner_detail(request, owner_id):
    owner = get_object_or_404(models.Owner, id=owner_id)
    properties = owner.properties.all()
    context = {
        'title': owner.name,
        'owner': owner,
        'properties': properties,
    }
    return render(request, 'catalog/owner_detail.html', context)

@login_required
def add_property(request):
    if request.method == 'POST':
        form = forms.PropertyForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Объект недвижимости успешно добавлен!')
            return redirect('property_list')
    else:
        form = forms.PropertyForm()
    
    context = {
        'title': 'Добавить объект недвижимости',
        'form': form,
    }
    return render(request, 'catalog/add_property.html', context)

@login_required
@staff_member_required
def add_inspection(request, property_id):
    property = get_object_or_404(models.Property, id=property_id)
    if request.method == 'POST':
        form = forms.PropertyInspectionForm(request.POST)
        if form.is_valid():
            inspection = form.save(commit=False)
            inspection.property = property
            inspection.save()
            messages.success(request, 'Инспекция успешно добавлена!')
            return redirect('property_detail', property_id=property.id)
    else:
        form = forms.PropertyInspectionForm(initial={'property': property})
    
    context = {
        'title': 'Добавить инспекцию',
        'form': form,
        'property': property,
    }
    return render(request, 'catalog/add_inspection.html', context)

@login_required
def contracts_list(request):
    contracts = models.Contract.objects.all().order_by('-contract_date')
    
    # Статистика для отчетности
    total_contracts = contracts.count()
    total_commission = contracts.aggregate(Sum('commission'))['commission__sum'] or 0
    total_tax = contracts.filter(tax_paid=True).aggregate(Sum('tax_amount'))['tax_amount__sum'] or 0
    
    context = {
        'title': 'Договоры',
        'contracts': contracts,
        'total_contracts': total_contracts,
        'total_commission': total_commission,
        'total_tax': total_tax,
    }
    return render(request, 'catalog/contracts_list.html', context)

@login_required
def add_contract(request):
    if request.method == 'POST':
        form = forms.ContractForm(request.POST)
        if form.is_valid():
            contract = form.save()
            # Обновляем статус объекта
            property = contract.property
            if contract.contract_type == 'sale':
                property.status = 'sold'
            elif contract.contract_type == 'rent':
                property.status = 'rented'
            property.save()
            
            messages.success(request, 'Договор успешно заключен!')
            return redirect('contracts_list')
    else:
        form = forms.ContractForm()
    
    context = {
        'title': 'Заключить договор',
        'form': form,
    }
    return render(request, 'catalog/add_contract.html', context)

@login_required
def reports(request):
    # Отчет для налоговых органов
    tax_report = models.Contract.objects.filter(tax_paid=True).values('contract_date__year', 'contract_date__month').annotate(
        total_amount=Sum('amount'),
        total_tax=Sum('tax_amount'),
        contracts_count=Count('id')
    ).order_by('-contract_date__year', '-contract_date__month')
    
    # Отчет для статистики
    stats_report = models.Property.objects.values('property_type', 'status').annotate(
        count=Count('id'),
        avg_price=models.Avg('price'),
        total_area=Sum('area')
    )
    
    context = {
        'title': 'Отчеты',
        'tax_report': tax_report,
        'stats_report': stats_report,
    }
    return render(request, 'catalog/reports.html', context)