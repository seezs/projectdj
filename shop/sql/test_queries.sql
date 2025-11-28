-- =============================================
-- ТЕСТОВЫЕ ЗАПРОСЫ ДЛЯ ИНТЕРНЕТ-МАГАЗИНА
-- =============================================

-- 1. Просмотр всех товаров с категориями
SELECT p.id, p.name, p.price, c.name as category, p.in_stock
FROM products p 
JOIN categories c ON p.category_id = c.id
ORDER BY p.price DESC;

-- 2. Статистика по категориям
SELECT 
    c.name as category,
    COUNT(p.id) as total_products,
    AVG(p.price) as avg_price,
    SUM(CASE WHEN p.in_stock THEN 1 ELSE 0 END) as in_stock_count
FROM categories c
LEFT JOIN products p ON c.id = p.category_id
GROUP BY c.id, c.name;

-- 3. Топ-5 самых дорогих товаров
SELECT name, price, in_stock
FROM products 
ORDER BY price DESC 
LIMIT 5;

-- 4. Товары, которых нет в наличии
SELECT name, price, 
       (SELECT name FROM categories WHERE id = products.category_id) as category
FROM products 
WHERE in_stock = FALSE;

-- 5. Общая стоимость товаров в каждой категории
SELECT 
    c.name as category,
    COUNT(p.id) as product_count,
    SUM(p.price) as total_value
FROM categories c
JOIN products p ON c.id = p.category_id
WHERE p.in_stock = TRUE
GROUP BY c.id, c.name;

-- 6. Последние 10 действий пользователей
SELECT u.username, ua.action, ua.action_details, ua.created_at
FROM user_actions ua
JOIN auth_user u ON ua.user_id = u.id
ORDER BY ua.created_at DESC
LIMIT 10;

-- 7. Статистика заказов по статусам
SELECT 
    status,
    COUNT(*) as order_count,
    AVG(total_price) as avg_order_value,
    SUM(total_price) as total_revenue
FROM orders
GROUP BY status;

-- 8. Популярные товары (по количеству в корзинах)
SELECT 
    p.name,
    p.price,
    COUNT(ci.id) as in_carts_count,
    SUM(ci.quantity) as total_quantity_in_carts
FROM products p
LEFT JOIN cart_items ci ON p.id = ci.product_id
GROUP BY p.id, p.name, p.price
ORDER BY in_carts_count DESC;

-- 9. Детализация конкретного заказа (замените 1 на нужный ID)
SELECT 
    o.id as order_id,
    u.username,
    o.total_price,
    o.status,
    o.created_at,
    p.name as product_name,
    oi.quantity,
    oi.price as unit_price,
    (oi.quantity * oi.price) as total_price
FROM orders o
JOIN auth_user u ON o.user_id = u.id
JOIN order_items oi ON o.id = oi.order_id
JOIN products p ON oi.product_id = p.id
WHERE o.id = 1;

-- 10. Ежедневная статистика заказов
SELECT 
    DATE(created_at) as order_date,
    COUNT(*) as orders_count,
    SUM(total_price) as daily_revenue,
    AVG(total_price) as avg_order_value
FROM orders
WHERE status != 'cancelled'
GROUP BY DATE(created_at)
ORDER BY order_date DESC;

-- =============================================
-- ДОПОЛНИТЕЛЬНЫЕ ТЕСТОВЫЕ ЗАПРОСЫ
-- =============================================

-- 11. Поиск товаров по названию
SELECT name, price, in_stock
FROM products 
WHERE name LIKE '%смартфон%' OR description LIKE '%смартфон%';

-- 12. Количество пользователей и заказов
SELECT 
    (SELECT COUNT(*) FROM auth_user) as total_users,
    (SELECT COUNT(*) FROM orders) as total_orders,
    (SELECT COUNT(*) FROM products) as total_products;

-- 13. Товары с ценой выше средней
SELECT name, price
FROM products
WHERE price > (SELECT AVG(price) FROM products)
ORDER BY price DESC;

-- 14. Активные корзины пользователей
SELECT 
    u.username,
    c.id as cart_id,
    COUNT(ci.id) as items_in_cart,
    SUM(ci.quantity * p.price) as cart_total
FROM carts c
JOIN auth_user u ON c.user_id = u.id
LEFT JOIN cart_items ci ON c.id = ci.cart_id
LEFT JOIN products p ON ci.product_id = p.id
GROUP BY u.username, c.id
HAVING COUNT(ci.id) > 0;

-- 15. История действий конкретного пользователя
SELECT action, action_details, created_at
FROM user_actions
WHERE user_id = 1  -- замените на нужный ID пользователя
ORDER BY created_at DESC
LIMIT 10;