from django.contrib import admin
from .models import Category, Product, Cart, CartItem, Order, OrderItem, Favorite, ContactMessage

class CartItemInline(admin.TabularInline):
    """Товары в корзине"""
    model = CartItem
    extra = 0
    readonly_fields = ['product', 'quantity']
    verbose_name = 'Товар в корзине'
    verbose_name_plural = 'Товары в корзине'

@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    """Админка корзин"""
    list_display = ['id', 'user', 'items_count', 'created_at']
    list_filter = ['created_at']
    search_fields = ['user__username']
    inlines = [CartItemInline]
    
    class Meta:
        verbose_name = 'Корзина'
        verbose_name_plural = 'Корзины'
    
    def items_count(self, obj):
        return obj.items.count()
    items_count.short_description = 'Товаров в корзине'

class OrderItemInline(admin.TabularInline):
    """Товары в заказе"""
    model = OrderItem
    extra = 0
    readonly_fields = ['product', 'quantity', 'price', 'get_total_price']  
    verbose_name = 'Товар в заказе'
    verbose_name_plural = 'Товары в заказе'
    
    def get_total_price(self, obj):
        if obj.price is not None and obj.quantity is not None:
            return f"{obj.total_price} ₽"
        return "0 ₽"
    get_total_price.short_description = 'Сумма'

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    """Админка заказов"""
    list_display = ['id', 'user', 'total_price', 'status', 'created_at', 'phone']
    list_filter = ['status', 'created_at']
    search_fields = ['user__username', 'phone', 'email', 'id']
    readonly_fields = ['created_at']
    inlines = [OrderItemInline]
    actions = ['mark_as_processing', 'mark_as_shipped', 'mark_as_delivered']
    
    class Meta:
        verbose_name = 'Заказ'
        verbose_name_plural = 'Заказы'
    
    def mark_as_processing(self, request, queryset):
        queryset.update(status='processing')
    mark_as_processing.short_description = "Перевести в обработку"
    
    def mark_as_shipped(self, request, queryset):
        queryset.update(status='shipped')
    mark_as_shipped.short_description = "Отметить как отправленные"
    
    def mark_as_delivered(self, request, queryset):
        queryset.update(status='delivered')
    mark_as_delivered.short_description = "Отметить как доставленные"

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """Админка категорий"""
    list_display = ['name', 'slug', 'products_count']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name', 'description']
    
    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
    
    def products_count(self, obj):
        return obj.product_set.count()
    products_count.short_description = 'Количество товаров'

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """Админка товаров"""
    list_display = ['name', 'price', 'category', 'in_stock', 'created_at']
    list_filter = ['category', 'in_stock']
    search_fields = ['name', 'description']
    list_editable = ['price', 'in_stock']
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ['created_at']
    actions = ['make_in_stock', 'make_out_of_stock']
    
    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'
    
    def make_in_stock(self, request, queryset):
        queryset.update(in_stock=True)
    make_in_stock.short_description = "Сделать доступными"
    
    def make_out_of_stock(self, request, queryset):
        queryset.update(in_stock=False)
    make_out_of_stock.short_description = "Сделать недоступными"

@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    """Админка элементов корзины"""
    list_display = ['id', 'cart', 'product', 'quantity', 'get_total_price']
    
    class Meta:
        verbose_name = 'Элемент корзины'
        verbose_name_plural = 'Элементы корзины'
    
    def get_total_price(self, obj):
        return f"{obj.total_price} ₽"
    get_total_price.short_description = 'Общая стоимость'

@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    """Админка элементов заказа"""
    list_display = ['id', 'order', 'product', 'quantity', 'price', 'get_total_price']
    
    class Meta:
        verbose_name = 'Элемент заказа'
        verbose_name_plural = 'Элементы заказа'
    
    def get_total_price(self, obj):
        return f"{obj.total_price} ₽"
    get_total_price.short_description = 'Общая стоимость'
@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ['user', 'product', 'created_at']
    list_filter = ['created_at']
    search_fields = ['user__username', 'product__name']

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'created_at', 'is_processed']
    list_filter = ['is_processed', 'created_at']
    search_fields = ['name', 'email', 'subject']
    readonly_fields = ['name', 'email', 'subject', 'message', 'created_at']
    
    actions = ['mark_as_processed']
    
    def mark_as_processed(self, request, queryset):
        queryset.update(is_processed=True)
    mark_as_processed.short_description = "Отметить как обработанные"