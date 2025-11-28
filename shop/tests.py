from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Category, Product, Cart, CartItem, Order

class ShopTests(TestCase):
    def setUp(self):
        """Настройка тестовых данных"""
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.category = Category.objects.create(
            name='Тестовая категория',
            description='Описание категории'
        )
        self.product = Product.objects.create(
            name='Тестовый товар',
            description='Описание товара',
            price=1000.00,
            category=self.category,
            in_stock=True
        )

    def test_home_page(self):
        """Тест главной страницы"""
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'index.html')

    def test_product_list(self):
        """Тест страницы списка товаров"""
        response = self.client.get(reverse('product_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Тестовый товар')

    def test_product_detail(self):
        """Тест страницы товара"""
        response = self.client.get(reverse('product_detail', args=[self.product.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.product.name)

    def test_user_registration(self):
        """Тест регистрации пользователя"""
        response = self.client.post(reverse('register'), {
            'username': 'newuser',
            'password1': 'complexpass123',
            'password2': 'complexpass123'
        })
        self.assertEqual(response.status_code, 302)  # Редирект после успешной регистрации

    def test_add_to_cart(self):
        """Тест добавления в корзину"""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('add_to_cart', args=[self.product.id]))
        self.assertEqual(response.status_code, 302)  # Редирект после добавления

    def test_cart_view(self):
        """Тест просмотра корзины"""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('cart'))
        self.assertEqual(response.status_code, 200)

    def test_order_creation(self):
        """Тест создания заказа"""
        self.client.login(username='testuser', password='testpass123')
        
        # Сначала добавляем товар в корзину
        self.client.get(reverse('add_to_cart', args=[self.product.id]))
        
        # Затем создаем заказ
        response = self.client.post(reverse('checkout'), {
            'address': 'Тестовый адрес',
            'phone': '+79999999999',
            'email': 'test@example.com'
        })
        self.assertEqual(response.status_code, 302)  # Редирект после создания заказа

class ModelTests(TestCase):
    def test_category_creation(self):
        """Тест создания категории"""
        category = Category.objects.create(
            name='Электроника',
            description='Техника и гаджеты'
        )
        self.assertEqual(str(category), 'Электроника')
        self.assertTrue(category.slug)  # Slug должен создаваться автоматически

    def test_product_creation(self):
        """Тест создания товара"""
        category = Category.objects.create(name='Тест')
        product = Product.objects.create(
            name='Телефон',
            description='Смартфон',
            price=50000.00,
            category=category
        )
        self.assertEqual(str(product), 'Телефон')
        self.assertTrue(product.slug)

    def test_cart_total_price(self):
        """Тест расчета общей стоимости корзины"""
        user = User.objects.create_user(username='user1', password='pass123')
        category = Category.objects.create(name='Тест')
        product = Product.objects.create(
            name='Товар',
            description='Описание',
            price=1000.00,
            category=category
        )
        
        cart = Cart.objects.create(user=user)
        cart_item = CartItem.objects.create(cart=cart, product=product, quantity=2)
        
        self.assertEqual(cart_item.total_price, 2000.00)
        self.assertEqual(cart.total_price, 2000.00)