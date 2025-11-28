from django.db import connection
from django.contrib.auth.models import User

class ShopDBManager:
    """Менеджер для работы с базой данных магазина через SQL"""
    
    @staticmethod
    def execute_sql(query, params=None):
        """Выполнение SQL запроса"""
        try:
            with connection.cursor() as cursor:
                cursor.execute(query, params or [])
                
                if query.strip().upper().startswith('SELECT'):
                    columns = [col[0] for col in cursor.description]
                    results = cursor.fetchall()
                    return {
                        'success': True,
                        'columns': columns,
                        'results': results,
                        'rowcount': len(results)
                    }
                else:
                    return {
                        'success': True,
                        'message': 'Запрос выполнен успешно',
                        'rowcount': cursor.rowcount
                    }
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    @staticmethod
    def log_user_action(user_id, action, product_id=None, details=None):
        """Логирование действий пользователя"""
        query = """
        INSERT INTO user_actions (user_id, action, product_id, action_details, created_at)
        VALUES (%s, %s, %s, %s, NOW())
        """
        return ShopDBManager.execute_sql(query, [user_id, action, product_id, details])
    
    @staticmethod
    def get_user_actions(user_id):
        """Получение действий пользователя"""
        query = """
        SELECT ua.action, ua.action_details, ua.created_at, p.name as product_name
        FROM user_actions ua
        LEFT JOIN shop_product p ON ua.product_id = p.id
        WHERE ua.user_id = %s
        ORDER BY ua.created_at DESC
        LIMIT 50
        """
        return ShopDBManager.execute_sql(query, [user_id])
    
    @staticmethod
    def get_popular_products():
        """Получение популярных товаров"""
        query = """
        SELECT p.id, p.name, p.price, COUNT(ua.id) as view_count
        FROM shop_product p
        LEFT JOIN user_actions ua ON p.id = ua.product_id AND ua.action = 'view_product'
        GROUP BY p.id, p.name, p.price
        ORDER BY view_count DESC
        LIMIT 10
        """
        return ShopDBManager.execute_sql(query)
    
    @staticmethod
    def get_sales_statistics():
        """Статистика продаж"""
        query = """
        SELECT 
            DATE(created_at) as sale_date,
            COUNT(*) as order_count,
            SUM(total_price) as total_revenue,
            AVG(total_price) as avg_order_value
        FROM shop_order 
        WHERE status = 'delivered'
        GROUP BY DATE(created_at)
        ORDER BY sale_date DESC
        LIMIT 30
        """
        return ShopDBManager.execute_sql(query)