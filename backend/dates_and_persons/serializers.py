from django.contrib.auth.models import User

from rest_framework import serializers
from .models import *


# ========================================
# СПРАВОЧНЫЕ СЕРИАЛИЗАТОРЫ
# ========================================

class StreetSerializer(serializers.ModelSerializer):
    """Сериализатор для улиц"""
    class Meta:
        model = Street
        fields = ['id', 'name']


class ProfessionSerializer(serializers.ModelSerializer):
    """Сериализатор для профессий"""
    class Meta:
        model = Profession
        fields = ['id', 'name']


class KeywordSerializer(serializers.ModelSerializer):
    """Сериализатор для ключевых слов"""
    class Meta:
        model = Keyword
        fields = ['id', 'keyword']


class BookSerializer(serializers.ModelSerializer):
    """Сериализатор для книг"""
    image = serializers.SerializerMethodField()  # ← ИЗМЕНЕНО

    def get_image(self, obj):  # ← ДОБАВЛЕНО
        if obj.image:
            return obj.image.name
        return None

    class Meta:
        model = Book
        fields = ['id', 'author', 'title', 'url', 'image']


# ========================================
# ОСНОВНЫЕ СЕРИАЛИЗАТОРЫ
# ========================================

class EventListSerializer(serializers.ModelSerializer):
    """Краткая информация о событии для списков"""
    street = StreetSerializer(read_only=True)  # ← Вложенная информация об улице
    day = serializers.IntegerField(read_only=True)  # ← @property из модели
    month = serializers.IntegerField(read_only=True)  # ← @property из модели

    class Meta:
        model = Event
        fields = [
            'id',
            'title',
            'date',
            'day',  # ← Для календаря
            'month',  # ← Для календаря
            'image',
            'street'
        ]


class EventDetailSerializer(serializers.ModelSerializer):
    """Полная информация о событии"""
    street = StreetSerializer(read_only=True)
    street_id = serializers.PrimaryKeyRelatedField(
        queryset=Street.objects.all(),
        source='street',  # связывает с полем модели street
        write_only=True
    )

    day = serializers.IntegerField(read_only=True)
    month = serializers.IntegerField(read_only=True)

    # Вложенные связи M:N
    persons = serializers.SerializerMethodField()  # ← Персоны события
    keywords = KeywordSerializer(many=True, read_only=True)
    books = BookSerializer(many=True, read_only=True)

    class Meta:
        model = Event
        fields = [
            'id',
            'title',
            'date',
            'day',
            'month',
            'description_html',
            'image',
            'street',
            'street_id',  # для записи
            'persons',  # ← Список связанных персон
            'keywords',
            'books'
        ]

    def get_persons(self, obj):
        """Возвращает краткую информацию о связанных персонах"""
        persons = obj.persons.all()
        return PersonListSerializer(persons, many=True).data




class PersonListSerializer(serializers.ModelSerializer):
    """Краткая информация о персоне для списков"""

    class Meta:
        model = Person
        fields = [
            'id',
            'last_name',
            'first_name',
            'middle_name',
            'full_name',  #
            'short_name',  #
            'birth_date',
            'death_date',
            'image'
        ]


class PersonDetailSerializer(serializers.ModelSerializer):
    """Полная информация о персоне"""

    # Вложенные связи M:N
    professions = ProfessionSerializer(many=True, read_only=True)
    streets = StreetSerializer(many=True, read_only=True)
    books = BookSerializer(many=True, read_only=True)
    keywords = KeywordSerializer(many=True, read_only=True)

    # Вычисляемые поля
    full_name = serializers.CharField(read_only=True)  # ← @property из модели
    short_name = serializers.CharField(read_only=True)  # ← @property из модели

    # События персоны
    events = serializers.SerializerMethodField()

    class Meta:
        model = Person
        fields = [
            'id',
            'last_name',
            'first_name',
            'middle_name',
            'full_name',  # ← "Иванов Иван Иванович"
            'short_name',  # ← "Иванов И.И."
            'birth_date',
            'death_date',
            'description_html',
            'article_html',
            'image',
            'professions',
            'streets',
            'books',
            'keywords',
            'events'  # ← Список событий персоны
        ]

    def get_events(self, obj):
        """Возвращает краткую информацию о событиях персоны"""
        events = obj.events.all()
        return EventListSerializer(events, many=True).data


# class EventSerializer(serializers.ModelSerializer):
#     image = serializers.SerializerMethodField()  # ← ИЗМЕНЕНО
#
#     def get_image(self, obj):  # ← ДОБАВЛЕНО
#         if obj.image:
#             return obj.image.name
#         return None
#
#     class Meta:
#         model = Event
#         fields = ['id', 'title', 'date', 'description_html', 'image', 'street']
#
#
#
# class PersonSerializer(serializers.ModelSerializer):
#     image = serializers.SerializerMethodField()  # ← ИЗМЕНЕНО
#
#     def get_image(self, obj):  # ← ДОБАВЛЕНО
#         if obj.image:
#             return obj.image.name
#         return None
#
#     class Meta:
#         model = Person
#         fields = '__all__'


# ========================================
# ПРОМЕЖУТОЧНЫЕ ТАБЛИЦЫ (для админки)
# ========================================

class PersonEventSerializer(serializers.ModelSerializer):
    """Связь Персона ↔ Событие"""
    class Meta:
        model = Person_event
        fields = '__all__'

class PersonKeywordSerializer(serializers.ModelSerializer):
    """Связь Персона ↔ Ключевое слово"""
    class Meta:
        model = Person_keyword
        fields = '__all__'

class EventKeywordSerializer(serializers.ModelSerializer):
    """Связь Событие ↔ Ключевое слово"""
    class Meta:
        model = Event_keyword
        fields = '__all__'

class PersonBookSerializer(serializers.ModelSerializer):
    """Связь Персона ↔ Книга"""
    class Meta:
        model = Person_book
        fields = '__all__'

class EventBookSerializer(serializers.ModelSerializer):
    """Связь Событие ↔ Книга"""
    class Meta:
        model = Event_book
        fields = '__all__'


class PersonProfessionSerializer(serializers.ModelSerializer):
    """Связь Персона ↔ Профессия"""
    class Meta:
        model = Person_profession
        fields = '__all__'


class PersonStreetSerializer(serializers.ModelSerializer):
    """Связь Персона ↔ Улица"""
    class Meta:
        model = Person_street
        fields = '__all__'




##########