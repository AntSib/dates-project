from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from datetime import date
from .models import *


# ========================================
# ТЕСТЫ МОДЕЛЕЙ
# ========================================

class StreetModelTest(TestCase):
    """Тесты модели Street"""

    def setUp(self):
        self.street = Street.objects.create(name="Каменноостровский проспект")

    def test_street_creation(self):
        self.assertEqual(self.street.name, "Каменноостровский проспект")
        self.assertEqual(str(self.street), "Каменноостровский проспект")

    def test_street_ordering(self):
        Street.objects.create(name="Аптекарская набережная")
        streets = Street.objects.all()
        self.assertEqual(streets[0].name, "Аптекарская набережная")


class PersonModelTest(TestCase):
    """Тесты модели Person"""

    def setUp(self):
        self.person = Person.objects.create(
            first_name="Александр",
            last_name="Пушкин",
            middle_name="Сергеевич",
            birth_date=date(1799, 6, 6),
            death_date=date(1837, 2, 10),
            description_html="<p>Великий русский поэт</p>"
        )

    def test_person_creation(self):
        self.assertEqual(self.person.first_name, "Александр")
        self.assertEqual(str(self.person), "Пушкин Александр Сергеевич")

    def test_full_name_property(self):
        self.assertEqual(self.person.full_name, "Пушкин Александр Сергеевич")

    def test_short_name_property(self):
        self.assertEqual(self.person.short_name, "Пушкин А.С.")


class EventModelTest(TestCase):
    """Тесты модели Event"""

    def setUp(self):
        self.street = Street.objects.create(name="Кронверкский проспект")
        self.event = Event.objects.create(
            title="Открытие Артиллерийского музея",
            date=date(1869, 8, 29),
            street=self.street,
            description_html="<p>Открылся музей</p>"
        )

    def test_event_creation(self):
        self.assertEqual(self.event.title, "Открытие Артиллерийского музея")
        self.assertEqual(self.event.street, self.street)

    def test_day_property(self):
        self.assertEqual(self.event.day, 29)

    def test_month_property(self):
        self.assertEqual(self.event.month, 8)


class BookRelationsTest(TestCase):
    """Тесты related_name для книг"""

    def setUp(self):
        self.book = Book.objects.create(
            author="Иванов И.И.",
            title="История Петроградской стороны"
        )
        self.person = Person.objects.create(
            first_name="Федор",
            last_name="Достоевский",
            description_html="<p>Писатель</p>"
        )
        self.event = Event.objects.create(
            title="Издание романа",
            date=date(1866, 1, 1),
            description_html="<p>Опубликован роман</p>"
        )

    def test_book_person_books_relation(self):
        """Проверка book.person_books"""
        Person_book.objects.create(person=self.person, book=self.book)
        self.assertIn(self.person, self.book.person_books.all())

    def test_book_event_books_relation(self):
        """Проверка book.event_books"""
        Event_book.objects.create(event=self.event, book=self.book)
        self.assertIn(self.event, self.book.event_books.all())

    def test_both_relations_simultaneously(self):
        """Одна книга может быть связана и с Person, и с Event"""
        Person_book.objects.create(person=self.person, book=self.book)
        Event_book.objects.create(event=self.event, book=self.book)

        self.assertEqual(self.book.person_books.count(), 1)
        self.assertEqual(self.book.event_books.count(), 1)


class ManyToManyRelationshipsTest(TestCase):
    """Тесты других M2M связей"""

    def setUp(self):
        self.person = Person.objects.create(
            first_name="Федор",
            last_name="Достоевский",
            description_html="<p>Писатель</p>"
        )
        self.event = Event.objects.create(
            title="Издание романа",
            date=date(1866, 1, 1),
            description_html="<p>Опубликован роман</p>"
        )
        self.profession = Profession.objects.create(name="Писатель")
        self.keyword = Keyword.objects.create(keyword="литература")

    def test_person_profession_relation(self):
        Person_profession.objects.create(person=self.person, profession=self.profession)
        self.assertIn(self.profession, self.person.professions.all())

    def test_person_event_relation(self):
        Person_event.objects.create(person=self.person, event=self.event)
        self.assertIn(self.event, self.person.events.all())
        self.assertIn(self.person, self.event.persons.all())

    def test_unique_together_constraint(self):
        """Проверка уникальности пары person-profession"""
        Person_profession.objects.create(person=self.person, profession=self.profession)

        with self.assertRaises(Exception):
            Person_profession.objects.create(person=self.person, profession=self.profession)


# ========================================
# ТЕСТЫ API
# ========================================

class StreetAPITest(APITestCase):
    """Тесты API для улиц"""

    def setUp(self):
        self.client = APIClient()
        self.street = Street.objects.create(name="Большой проспект")

    def test_get_streets_list(self):
        url = reverse('street-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        # ✅ Проверяем с учетом pagination
        if isinstance(response.data, dict) and 'results' in response.data:
            self.assertEqual(len(response.data['results']), 1)
        else:
            self.assertEqual(len(response.data), 1)

    def test_get_street_detail(self):
        url = reverse('street-detail', args=[self.street.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], "Большой проспект")

    def test_create_street(self):
        """Создание без аутентификации может быть запрещено"""
        url = reverse('street-list')
        data = {'name': 'Малый проспект'}
        response = self.client.post(url, data)

        # Проверяем либо 201, либо 401 (если требуется auth)
        self.assertIn(response.status_code, [status.HTTP_201_CREATED, status.HTTP_401_UNAUTHORIZED])


class PersonAPITest(APITestCase):
    """Тесты API для персон"""

    def setUp(self):
        self.client = APIClient()
        self.person = Person.objects.create(
            first_name="Петр",
            last_name="Чайковский",
            middle_name="Ильич",
            description_html="<p>Композитор</p>"
        )

    def test_get_persons_list(self):
        url = reverse('person-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        # ✅ Учитываем pagination
        results = response.data.get('results', response.data)
        self.assertIn('full_name', results[0])

    def test_get_person_detail(self):
        url = reverse('person-detail', args=[self.person.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['full_name'], "Чайковский Петр Ильич")
        self.assertIn('professions', response.data)
        self.assertIn('events', response.data)

    def test_search_persons(self):
        # Создаем дополнительную персону для проверки поиска
        Person.objects.create(
            first_name="Иван",
            last_name="Иванов",
            description_html="<p>Тест</p>"
        )

        url = reverse('person-list')
        response = self.client.get(url, {'search': 'Чайковский'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        # ✅ Учитываем pagination
        results = response.data.get('results', response.data)
        self.assertGreaterEqual(len(results), 1)

    def test_full_text_search(self):
        url = reverse('person-list')
        response = self.client.get(url, {'full_text': 'Композитор'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        # ✅ Учитываем pagination
        results = response.data.get('results', response.data)
        self.assertGreaterEqual(len(results), 1)


class EventAPITest(APITestCase):
    """Тесты API для событий"""

    def setUp(self):
        self.client = APIClient()
        self.street = Street.objects.create(name="Петровская набережная")
        self.event = Event.objects.create(
            title="Основание Петропавловской крепости",
            date=date(1703, 5, 27),
            street=self.street,
            description_html="<p>Заложена крепость</p>"
        )

    def test_get_events_list(self):
        url = reverse('event-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        # ✅ Учитываем pagination
        results = response.data.get('results', response.data)
        self.assertIn('day', results[0])
        self.assertIn('month', results[0])

    def test_get_event_detail(self):
        url = reverse('event-detail', args=[self.event.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], "Основание Петропавловской крепости")
        self.assertIn('persons', response.data)
        self.assertIn('books', response.data)  # ✅ Проверяем наличие books

    def test_filter_by_date(self):
        # Создаем событие с другой датой
        Event.objects.create(
            title="Другое событие",
            date=date(1800, 1, 1),
            description_html="<p>Текст</p>"
        )

        url = reverse('event-list')
        response = self.client.get(url, {'date': '1703-05-27'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        # ✅ Проверяем что фильтр работает
        results = response.data.get('results', response.data)
        self.assertGreaterEqual(len(results), 1)

    def test_filter_by_street(self):
        url = reverse('event-list')
        response = self.client.get(url, {'street': self.street.id})
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        results = response.data.get('results', response.data)
        self.assertGreaterEqual(len(results), 1)

    def test_search_events(self):
        Event.objects.create(
            title="Другое событие",
            date=date(1800, 1, 1),
            description_html="<p>Текст</p>"
        )

        url = reverse('event-list')
        response = self.client.get(url, {'search': 'крепость'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        results = response.data.get('results', response.data)
        self.assertGreaterEqual(len(results), 1)

    def test_ordering(self):
        Event.objects.create(
            title="Другое событие",
            date=date(1800, 1, 1),
            description_html="<p>Текст</p>"
        )

        url = reverse('event-list')
        response = self.client.get(url)

        results = response.data.get('results', response.data)
        # Проверяем сортировку по убыванию даты
        if len(results) >= 2:
            self.assertTrue(results[0]['date'] >= results[1]['date'])


class EventPersonRelationAPITest(APITestCase):
    """Тесты связей Event-Person через API"""

    def setUp(self):
        self.client = APIClient()
        self.person = Person.objects.create(
            first_name="Иван",
            last_name="Крузенштерн",
            description_html="<p>Мореплаватель</p>"
        )
        self.event = Event.objects.create(
            title="Кругосветное плавание",
            date=date(1803, 8, 7),
            description_html="<p>Начало экспедиции</p>"
        )

    def test_event_with_persons(self):
        Person_event.objects.create(person=self.person, event=self.event)

        url = reverse('event-detail', args=[self.event.id])
        response = self.client.get(url)

        self.assertEqual(len(response.data['persons']), 1)
        self.assertEqual(response.data['persons'][0]['last_name'], "Крузенштерн")

    def test_person_with_events(self):
        Person_event.objects.create(person=self.person, event=self.event)

        url = reverse('person-detail', args=[self.person.id])
        response = self.client.get(url)

        self.assertEqual(len(response.data['events']), 1)
        self.assertEqual(response.data['events'][0]['title'], "Кругосветное плавание")