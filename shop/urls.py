from django.contrib.auth import views as auth_views
from django.urls import path
from . import views
from . import crud_views

urlpatterns = [
    path('', views.index, name='home'),
    path('products/', views.product_list, name='product_list'),
    path('products/<int:product_id>/', views.product_detail, name='product_detail'),
    path('cart/', views.cart_view, name='cart'),
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/update/<int:item_id>/', views.update_cart_item, name='update_cart_item'),
    path('cart/remove/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('order/success/<int:order_id>/', views.order_success, name='order_success'),
    path('orders/', views.order_history, name='order_history'),
    path('orders/<int:order_id>/', views.order_detail, name='order_detail'),

    path('login/', views.custom_login, name='login'),
    path('register/', views.register, name='register'),
    path('logout/', views.custom_logout, name='logout'),

    path('manage/products/', crud_views.product_manage, name='product_manage'),
    path('manage/products/create/', crud_views.product_create, name='product_create'),
    path('manage/products/<int:product_id>/edit/', crud_views.product_edit, name='product_edit'),
    path('manage/products/<int:product_id>/delete/', crud_views.product_delete, name='product_delete'),
    path('manage/categories/', crud_views.category_manage, name='category_manage'),
    path('manage/categories/create/', crud_views.category_create, name='category_create'),
    path('manage/categories/<int:category_id>/edit/', crud_views.category_edit, name='category_edit'),
    path('manage/categories/<int:category_id>/delete/', crud_views.category_delete, name='category_delete'),

    path('favorites/', views.favorites_list, name='favorites'),
    path('favorites/add/<int:product_id>/', views.add_to_favorite, name='add_to_favorite'),
    path('favorites/remove/<int:product_id>/', views.remove_from_favorite, name='remove_from_favorite'),
    path('contact/', views.contact, name='contact'),
    
    path('password-reset/', 
        auth_views.PasswordResetView.as_view(
            template_name='password_reset.html',
            email_template_name='password_reset_email.html',
            subject_template_name='password_reset_subject.txt',
            success_url='/password-reset/done/'
        ), 
        name='password_reset'),
    
    path('password-reset/done/', 
        auth_views.PasswordResetDoneView.as_view(
            template_name='password_reset_done.html'
        ), 
        name='password_reset_done'),
    
    path('password-reset-confirm/<uidb64>/<token>/', 
        auth_views.PasswordResetConfirmView.as_view(
            template_name='password_reset_confirm.html',
            success_url='/password-reset-complete/'
        ), 
        name='password_reset_confirm'),
    
    path('password-reset-complete/', 
        auth_views.PasswordResetCompleteView.as_view(
            template_name='password_reset_complete.html'
        ), 
        name='password_reset_complete'),
]