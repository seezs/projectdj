from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, JsonResponse
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from .models import Product, Category, Cart, CartItem, Order, OrderItem
from django.contrib.auth import logout
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from .db_utils import ShopDBManager
from .models import Favorite, ContactMessage
from .forms import CustomUserCreationForm  # ← ДОБАВЬТЕ ЭТОТ ИМПОРТ

@login_required
def add_to_favorite(request, product_id):
    """Добавление товара в избранное"""
    product = get_object_or_404(Product, id=product_id)
    
    # Проверяем, не добавлен ли уже товар
    favorite, created = Favorite.objects.get_or_create(
        user=request.user,
        product=product
    )
    
    if created:
        messages.success(request, f'Товар "{product.name}" добавлен в избранное')
        
        ShopDBManager.log_user_action(
            user_id=request.user.id,
            action='add_to_favorite',
            product_id=product_id,
            details=f'Added to favorites: {product.name}'
        )
    else:
        messages.info(request, f'Товар "{product.name}" уже в избранном')
    
    return redirect('product_detail', product_id=product_id)

@login_required
def remove_from_favorite(request, product_id):
    """Удаление товара из избранного"""
    product = get_object_or_404(Product, id=product_id)
    
    Favorite.objects.filter(user=request.user, product=product).delete()
    
    messages.success(request, f'Товар "{product.name}" удален из избранного')
    
    ShopDBManager.log_user_action(
        user_id=request.user.id,
        action='remove_from_favorite',
        product_id=product_id,
        details=f'Removed from favorites: {product.name}'
    )
    
    return redirect('favorites')

@login_required
def favorites_list(request):
    """Страница избранных товаров"""
    favorites = Favorite.objects.filter(user=request.user).select_related('product')
    
    ShopDBManager.log_user_action(
        user_id=request.user.id,
        action='view_favorites',
        product_id=None,
        details='Viewed favorites page'
    )
    
    return render(request, 'favorites.html', {'favorites': favorites})

def contact(request):
    """Страница обратной связи"""
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message_text = request.POST.get('message')
        
        if name and email and subject and message_text:
            # Сохраняем в базу данных
            contact_message = ContactMessage.objects.create(
                name=name,
                email=email,
                subject=subject,
                message=message_text
            )
            
            # Отправляем email
            try:
                from django.core.mail import send_mail
                
                email_subject = f'Обратная связь от {name}: {subject}'
                email_message = f"""
Поступило новое сообщение через форму обратной связи:

Имя: {name}
Email: {email}
Тема: {subject}

Сообщение:
{message_text}

---
Это письмо отправлено автоматически с сайта интернет-магазина.
                """
                
                send_mail(
                    email_subject,
                    email_message,
                    'zzefir77@gmail.com',  # от кого
                    ['zzefir77@gmail.com'],  # кому (ваш email)
                    fail_silently=False,
                )
                
                messages.success(request, 'Ваше сообщение отправлено! Мы ответим вам в ближайшее время.')
                print(f"✅ Email отправлен: {subject} от {email}")
                
            except Exception as e:
                messages.success(request, 'Сообщение сохранено! При отправке email произошла ошибка.')
                print(f"❌ Ошибка отправки email: {e}")
            
            # Логируем действие
            if request.user.is_authenticated:
                ShopDBManager.log_user_action(
                    user_id=request.user.id,
                    action='send_contact_message',
                    product_id=None,
                    details=f'Contact: {subject}'
                )
            
            return redirect('contact')
        else:
            messages.error(request, 'Пожалуйста, заполните все поля.')
    
    return render(request, 'contact.html')

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)  # ← ИСПОЛЬЗУЙТЕ КАСТОМНУЮ ФОРМУ
        if form.is_valid():
            user = form.save()
            Cart.objects.create(user=user)
            login(request, user)
            messages.success(request, f'Аккаунт создан! Добро пожаловать, {user.username}!')
            return redirect('home')
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме.')
    else:
        form = CustomUserCreationForm()  # ← ИСПОЛЬЗУЙТЕ КАСТОМНУЮ ФОРМУ
    return render(request, 'register.html', {'form': form})

def custom_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Добро пожаловать, {username}!')
                return redirect('home')
        else:
            messages.error(request, 'Неверное имя пользователя или пароль.')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

def custom_logout(request):
    logout(request)
    messages.success(request, 'Вы успешно вышли из системы.')
    return redirect('home')

def index(request):
    featured_products = Product.objects.filter(in_stock=True)[:8]
    categories = Category.objects.all() 
    return render(request, 'index.html', {
        'featured_products': featured_products,
        'categories': categories
    })

def product_list(request):
    category_slug = request.GET.get('category')
    search_query = request.GET.get('search', '')
    products = Product.objects.filter(in_stock=True)
    
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)
    else:
        category = None
    
    if search_query:
        products = products.filter(name__icontains=search_query)
    
    categories = Category.objects.all()
    return render(request, 'product_list.html', {
        'products': products,
        'categories': categories,
        'current_category': category,
        'search_query': search_query
    })

def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id, in_stock=True)
    related_products = Product.objects.filter(
        category=product.category, 
        in_stock=True
    ).exclude(id=product.id)[:4]
 
    if request.user.is_authenticated:
        ShopDBManager.log_user_action(
            user_id=request.user.id,
            action='view_product',
            product_id=product_id,
            details=f'Viewed product: {product.name}'
        )
    
    return render(request, 'product_detail.html', {
        'product': product,
        'related_products': related_products
    })

@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart, created = Cart.objects.get_or_create(user=request.user)
    
    try:
        cart_item = CartItem.objects.get(cart=cart, product=product)
        cart_item.quantity += 1
        cart_item.save()
        messages.success(request, f'Количество товара "{product.name}" увеличено в корзине')
        
        ShopDBManager.log_user_action(
            user_id=request.user.id,
            action='update_cart',
            product_id=product_id,
            details=f'Increased quantity to {cart_item.quantity}'
        )
    except CartItem.DoesNotExist:
        cart_item = CartItem.objects.create(cart=cart, product=product, quantity=1)
        messages.success(request, f'Товар "{product.name}" добавлен в корзину')
        
        ShopDBManager.log_user_action(
            user_id=request.user.id,
            action='add_to_cart',
            product_id=product_id,
            details='Added to cart'
        )
    
    return redirect('product_detail', product_id=product_id)

@login_required
def cart_view(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    context = {
        'cart': cart,
        'total_price': cart.total_price
    }
    return render(request, 'cart.html', context)

@login_required
def update_cart_item(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))
        if quantity > 0:
            cart_item.quantity = quantity
            cart_item.save()
            messages.success(request, 'Корзина обновлена')
            
            ShopDBManager.log_user_action(
                user_id=request.user.id,
                action='update_cart_quantity',
                product_id=cart_item.product.id,
                details=f'Updated quantity to {quantity}'
            )
        else:
            cart_item.delete()
            messages.success(request, 'Товар удален из корзины')

            ShopDBManager.log_user_action(
                user_id=request.user.id,
                action='remove_from_cart',
                product_id=cart_item.product.id,
                details='Removed from cart'
            )
    
    return redirect('cart')

@login_required
def remove_from_cart(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    product_id = cart_item.product.id
    cart_item.delete()
    messages.success(request, 'Товар удален из корзины')

    ShopDBManager.log_user_action(
        user_id=request.user.id,
        action='remove_from_cart',
        product_id=product_id,
        details='Removed from cart'
    )
    
    return redirect('cart')

@login_required
def checkout(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    
    if not cart.items.exists():
        messages.error(request, 'Ваша корзина пуста')
        return redirect('cart')
    
    if request.method == 'POST':
        try:
            order = Order(
                user=request.user,
                total_price=cart.total_price,
                shipping_address=request.POST.get('address', ''),
                phone=request.POST.get('phone', ''),
                email=request.POST.get('email', '')
            )
            order.save()
            
            for cart_item in cart.items.all():
                OrderItem.objects.create(
                    order=order,
                    product=cart_item.product,
                    quantity=cart_item.quantity,
                    price=cart_item.product.price
                )

            ShopDBManager.log_user_action(
                user_id=request.user.id,
                action='create_order',
                product_id=None,
                details=f'Order #{order.id}, Total: {order.total_price}'
            )
            
            cart.items.all().delete()
            messages.success(request, f'Заказ #{order.id} успешно создан!')
            return redirect('order_success', order_id=order.id)
            
        except Exception as e:
            messages.error(request, f'Ошибка при создании заказа: {str(e)}')
    
    context = {
        'cart': cart,
        'total_price': cart.total_price
    }
    return render(request, 'checkout.html', context)

@login_required
def order_success(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)

    ShopDBManager.log_user_action(
        user_id=request.user.id,
        action='view_order_success',
        product_id=None,
        details=f'Viewed order success page for order #{order_id}'
    )
    
    return render(request, 'order_success.html', {'order': order})

@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')

    ShopDBManager.log_user_action(
        user_id=request.user.id,
        action='view_order_history',
        product_id=None,
        details='Viewed order history'
    )
    
    return render(request, 'order_history.html', {'orders': orders})

@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)

    ShopDBManager.log_user_action(
        user_id=request.user.id,
        action='view_order_detail',
        product_id=None,
        details=f'Viewed order details for order #{order_id}'
    )
    
    return render(request, 'order_detail.html', {'order': order})

@login_required
@user_passes_test(lambda u: u.is_staff)
def database_stats(request):
    """Страница статистики базы данных"""
    
    popular_products = ShopDBManager.get_popular_products()
    sales_stats = ShopDBManager.get_sales_statistics()
    user_actions = ShopDBManager.get_user_actions(request.user.id)

    stats_query = """
    SELECT 
        (SELECT COUNT(*) FROM auth_user) as total_users,
        (SELECT COUNT(*) FROM shop_product) as total_products,
        (SELECT COUNT(*) FROM shop_order) as total_orders,
        (SELECT COUNT(*) FROM user_actions) as total_actions
    """
    general_stats = ShopDBManager.execute_sql(stats_query)
    
    context = {
        'popular_products': popular_products,
        'sales_stats': sales_stats,
        'user_actions': user_actions,
        'general_stats': general_stats.get('results', [])[0] if general_stats['success'] else None
    }
    
    return render(request, 'database_stats.html', context)