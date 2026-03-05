from django.db.models import Q
from django.conf import settings
from django_filters.rest_framework import DjangoFilterBackend
from .models import *
from .serializers import *
from rest_framework import viewsets, filters


# REST_FRAMEWORK

# ========================================
# СПРАВОЧНИКИ
# ========================================

class StreetRestFrameworkView(viewsets.ModelViewSet):
    """API endpoint для улиц"""
    queryset = Street.objects.all()
    serializer_class = StreetSerializer


class ProfessionRestFrameworkView(viewsets.ModelViewSet):
    """API endpoint для профессий"""
    queryset = Profession.objects.all()
    serializer_class = ProfessionSerializer


class BookRestFrameworkView(viewsets.ModelViewSet):
    """API endpoint для книг"""
    queryset = Book.objects.all()
    serializer_class = BookSerializer


class KeywordRestFrameworkView(viewsets.ModelViewSet):
    """API endpoint для ключевых слов"""
    queryset = Keyword.objects.all()
    serializer_class = KeywordSerializer



# EVENT
# class EventRestFrameworkView(viewsets.ModelViewSet):
#     queryset = Event.objects.all()
#     serializer_class = EventSerializer
#


# ========================================
# ОСНОВНЫЕ МОДЕЛИ
# ========================================

class EventRestFrameworkView(viewsets.ModelViewSet):
    """
    API endpoint для событий

    Автоматически использует разные serializers:
    - EventListSerializer для списка (GET /api/v1/event/)
    - EventDetailSerializer для деталей (GET /api/v1/event/394/)
    """
    queryset = Event.objects.all()
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]

    filterset_fields = ['date', 'street']
    search_fields = ['title', 'description_html']
    ordering_fields = ['date', 'title']
    ordering = ['-date']

    def get_serializer_class(self):
        """Выбираем serializer в зависимости от action"""
        if self.action == 'list':
            return EventListSerializer  # ← Для списка (краткая информация)
        return EventDetailSerializer    # ← Для деталей (полная информация со связями)

# PERSON
# class PersonRestFrameworkView(viewsets.ModelViewSet):
#     queryset = Person.objects.all()
#     serializer_class = PersonSerializer

class PersonRestFrameworkView(viewsets.ModelViewSet):
    """
    API endpoint для персон

    Автоматически использует разные serializers:
    - PersonListSerializer для списка
    - PersonDetailSerializer для деталей
    """
    queryset = Person.objects.all()
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]

    # Поиск по полям
    search_fields = ['first_name', 'last_name', 'middle_name']

    # Сортировка
    ordering_fields = ['last_name', 'birth_date']
    ordering = ['last_name']

    def get_serializer_class(self):
        """Выбираем serializer в зависимости от action"""
        if self.action == 'list':
            return PersonListSerializer   # ← Для списка
        return PersonDetailSerializer     # ← Для деталей

    def get_queryset(self):
        """Дополнительная фильтрация"""
        queryset = super().get_queryset()

        # Полнотекстовый поиск (опционально)
        full_text = self.request.query_params.get('full_text', None)
        if full_text:
            from django.db.models import Q
            queryset = queryset.filter(
                Q(first_name__icontains=full_text) |
                Q(last_name__icontains=full_text) |
                Q(middle_name__icontains=full_text) |
                Q(description_html__icontains=full_text) |
                Q(article_html__icontains=full_text)
            )

        return queryset


# ========================================
# ПРОМЕЖУТОЧНЫЕ ТАБЛИЦЫ (Many-to-Many)
# ========================================

class PersonEventRestFrameworkView(viewsets.ModelViewSet):
    """API endpoint для связей Персона ↔ Событие"""
    queryset = Person_event.objects.all()
    serializer_class = PersonEventSerializer


class PersonKeywordRestFrameworkView(viewsets.ModelViewSet):
    """API endpoint для связей Персона ↔ Тег"""
    queryset = Person_keyword.objects.all()
    serializer_class = PersonKeywordSerializer


class EventKeywordRestFrameworkView(viewsets.ModelViewSet):
    """API endpoint для связей Событие ↔ Тег"""
    queryset = Event_keyword.objects.all()
    serializer_class = EventKeywordSerializer


class PersonBookRestFrameworkView(viewsets.ModelViewSet):
    """API endpoint для связей Персона ↔ Книга"""
    queryset = Person_book.objects.all()
    serializer_class = PersonBookSerializer


class EventBookRestFrameworkView(viewsets.ModelViewSet):
    """API endpoint для связей Событие ↔ Книга"""
    queryset = Event_book.objects.all()
    serializer_class = EventBookSerializer


class PersonProfessionRestFrameworkView(viewsets.ModelViewSet):
    """API endpoint для связей Персона ↔ Профессия"""
    queryset = Person_profession.objects.all()
    serializer_class = PersonProfessionSerializer


class PersonStreetRestFrameworkView(viewsets.ModelViewSet):
    """API endpoint для связей Персона ↔ Улица"""
    queryset = Person_street.objects.all()
    serializer_class = PersonStreetSerializer

#   <link href="{% static 'assets/css/vendor/hs.megamenu.css' %}?{% now 'U' %}" rel="stylesheet">
