# test_email_settings.py
import os
import django
from django.core.mail import send_mail, EmailMessage
from django.conf import settings

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'metanit.settings')
django.setup()

def test_email():
    print("🔄 Тестируем отправку email...")
    print(f"EMAIL_HOST: {settings.EMAIL_HOST}")
    print(f"EMAIL_PORT: {settings.EMAIL_PORT}")
    print(f"EMAIL_HOST_USER: {settings.EMAIL_HOST_USER}")
    
    try:
        # Простой тест
        send_mail(
            'Тест отправки email из Django',
            'Это тестовое письмо от вашего интернет-магазина. Если вы это видите - email работает!',
            'zzefir77@gmail.com',
            ['zzefir77@gmail.com'],
            fail_silently=False,
        )
        print("✅ Письмо отправлено успешно!")
        print("📧 Проверьте почту zzefir77@gmail.com (и папку Спам)")
        
    except Exception as e:
        print(f"❌ Ошибка отправки: {e}")
        print(f"🔧 Детали ошибки:")
        print(f"   Тип: {type(e).__name__}")
        print(f"   Сообщение: {str(e)}")
        
        # Дополнительная диагностика
        if "SSL" in str(e):
            print("💡 Попробуйте изменить EMAIL_USE_TLS на False и EMAIL_USE_SSL на True")
        elif "authentication" in str(e).lower():
            print("💡 Проверьте пароль приложения Gmail")
        elif "connection" in str(e).lower():
            print("💡 Проверьте интернет-соединение и настройки SMTP")

if __name__ == "__main__":
    test_email()