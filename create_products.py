import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'metanit.settings')
django.setup()

from hello.models import Category, Product

categories_data = [
    {'name': 'Электроника', 'slug': 'electronics'},
    {'name': 'Одежда', 'slug': 'clothing'},
    {'name': 'Книги', 'slug': 'books'},
    {'name': 'Спорт', 'slug': 'sports'},
]

for cat_data in categories_data:
    Category.objects.get_or_create(**cat_data)

products_data = [
    {
        'name': 'Смартфон iPhone 15',
        'price': 89990,
        'category': Category.objects.get(slug='electronics'),
        'description': 'Новый iPhone с мощным процессом и отличной камерой. 128 ГБ памяти.'
    },
    {
        'name': 'Ноутбук Dell XPS',
        'price': 129990,
        'category': Category.objects.get(slug='electronics'),
        'description': 'Мощный ноутбук для работы и игр. 16 ГБ ОЗУ, SSD 512 ГБ.'
    },
    {
        'name': 'Наушники Sony',
        'price': 15990,
        'category': Category.objects.get(slug='electronics'),
        'description': 'Беспроводные наушники с шумоподавлением.'
    },
    {
        'name': 'Футболка хлопковая',
        'price': 1990,
        'category': Category.objects.get(slug='clothing'),
        'description': 'Мужская футболка из 100% хлопка. Размеры: S, M, L, XL.'
    },
    {
        'name': 'Джинсы классические',
        'price': 4990,
        'category': Category.objects.get(slug='clothing'),
        'description': 'Классические синие джинсы. Универсальный размер.'
    },
    {
        'name': 'Куртка зимняя',
        'price': 8990,
        'category': Category.objects.get(slug='clothing'),
        'description': 'Теплая зимняя куртка с утеплителем.'
    },
    {
        'name': 'Книга "Python для начинающих"',
        'price': 2490,
        'category': Category.objects.get(slug='books'),
        'description': 'Лучшая книга для изучения Python с нуля. 400 страниц.'
    },
    {
        'name': 'Книга "Веб-разработка на Django"',
        'price': 2990,
        'category': Category.objects.get(slug='books'),
        'description': 'Подробное руководство по созданию сайтов на Django.'
    },
    {
        'name': 'Фитнес-браслет Xiaomi',
        'price': 2990,
        'category': Category.objects.get(slug='sports'),
        'description': 'Умный браслет с отслеживанием пульса и сна.'
    },
    {
        'name': 'Беговая дорожка',
        'price': 24990,
        'category': Category.objects.get(slug='sports'),
        'description': 'Электрическая беговая дорожка для дома.'
    },
    {
        'name': 'Гантели 5 кг',
        'price': 1490,
        'category': Category.objects.get(slug='sports'),
        'description': 'Набор гантелей 2x5 кг для домашних тренировок.'
    },
    {
        'name': 'Планшет Samsung',
        'price': 34990,
        'category': Category.objects.get(slug='electronics'),
        'description': '10-дюймовый планшет с стилусом. Идеален для работы.'
    }
]

for i, prod_data in enumerate(products_data, 1):

    slug = prod_data['name'].lower().replace(' ', '-').replace('"', '').replace('«', '').replace('»', '')
    
    product, created = Product.objects.get_or_create(
        name=prod_data['name'],
        defaults={
            'price': prod_data['price'],
            'category': prod_data['category'],
            'description': prod_data['description'],
            'slug': slug
        }
    )
    
    if created:
        print(f'{i}. Добавлен: {product.name} - {product.price} руб.')
    else:
        print(f'{i}. Уже существует: {product.name}')

print(f'\n✅ Всего добавлено товаров: {Product.objects.count()}')