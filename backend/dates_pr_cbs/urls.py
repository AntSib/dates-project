from django.contrib import admin
from django.urls import include, path
from django.shortcuts import redirect
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
# from rest_framework import routers
# from dates_and_persons import views

# Создаем роутер для API
# router = routers.DefaultRouter()
# router.register(r'persons', views.PersonRestFrameworkView, basename='person')
# router.register(r'events', views.EventRestFrameworkView, basename='event')
# router.register(r'keywords', views.KeywordRestFrameworkView, basename='keyword')
# router.register(r'streets', views.StreetRestFrameworkView, basename='street')
# router.register(r'professions', views.ProfessionRestFrameworkView, basename='profession')
# router.register(r'books', views.BookRestFrameworkView, basename='book')

urlpatterns = [
    # Редирект главной страницы на фронтенд
    path('', lambda request: redirect('http://localhost:3001/', permanent=False)),

    # Админка
    path('admin/', admin.site.urls),

    # API эндпоинты
    # path('api/', include(router.urls)),

    # Подключить приложение со всеми маршрутами
    path('', include('dates_and_persons.urls')),

    # Swagger документация
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
]

# Настроить ссылку "Открыть сайт" в админке
from django.contrib import admin as django_admin
django_admin.site.site_url = 'http://localhost:3001/'