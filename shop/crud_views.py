from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import user_passes_test
from django.utils.text import slugify
from .models import Product, Category
from .forms import ProductForm, CategoryForm

def staff_required(function=None):
    """Декоратор для проверки staff статуса"""
    actual_decorator = user_passes_test(
        lambda u: u.is_staff,
        login_url='/login/',
        redirect_field_name=None
    )
    if function:
        return actual_decorator(function)
    return actual_decorator

@staff_required
def product_manage(request):
    """Страница управления товарами"""
    products = Product.objects.all().order_by('-created_at')
    return render(request, 'product_manage.html', {'products': products})

@staff_required
def product_create(request):
    """Создание нового товара"""
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.slug = slugify(product.name)
            product.save()
            messages.success(request, f'Товар "{product.name}" успешно создан!')
            return redirect('product_manage')
    else:
        form = ProductForm()
    
    return render(request, 'product_form.html', {
        'form': form,
        'title': 'Добавление товара',
        'action': 'Создать товар'
    })

@staff_required
def product_edit(request, product_id):
    """Редактирование товара"""
    product = get_object_or_404(Product, id=product_id)
    
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            product = form.save(commit=False)
            product.slug = slugify(product.name)
            product.save()
            messages.success(request, f'Товар "{product.name}" успешно обновлен!')
            return redirect('product_manage')
    else:
        form = ProductForm(instance=product)
    
    return render(request, 'product_form.html', {
        'form': form,
        'title': 'Редактирование товара',
        'action': 'Сохранить изменения',
        'product': product
    })

@staff_required
def product_delete(request, product_id):
    """Удаление товара"""
    product = get_object_or_404(Product, id=product_id)
    
    if request.method == 'POST':
        product_name = product.name
        product.delete()
        messages.success(request, f'Товар "{product_name}" успешно удален!')
        return redirect('product_manage')
    
    return render(request, 'product_confirm_delete.html', {'product': product})

@staff_required
def category_manage(request):
    """Страница управления категориями"""
    categories = Category.objects.all().order_by('name')
    return render(request, 'category_manage.html', {'categories': categories})

@staff_required
def category_create(request):
    """Создание новой категории"""
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            category = form.save(commit=False)
            category.slug = slugify(category.name)
            category.save()
            messages.success(request, f'Категория "{category.name}" успешно создана!')
            return redirect('category_manage')
    else:
        form = CategoryForm()
    
    return render(request, 'category_form.html', {
        'form': form,
        'title': 'Добавление категории',
        'action': 'Создать категорию'
    })

@staff_required
def category_edit(request, category_id):
    """Редактирование категории"""
    category = get_object_or_404(Category, id=category_id)
    
    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            category = form.save(commit=False)
            category.slug = slugify(category.name)
            category.save()
            messages.success(request, f'Категория "{category.name}" успешно обновлена!')
            return redirect('category_manage')
    else:
        form = CategoryForm(instance=category)
    
    return render(request, 'category_form.html', {
        'form': form,
        'title': 'Редактирование категории',
        'action': 'Сохранить изменения',
        'category': category
    })

@staff_required
def category_delete(request, category_id):
    """Удаление категории"""
    category = get_object_or_404(Category, id=category_id)
    
    if request.method == 'POST':
        category_name = category.name
        category.delete()
        messages.success(request, f'Категория "{category_name}" успешно удалена!')
        return redirect('category_manage')
    
    return render(request, 'category_confirm_delete.html', {'category': category})