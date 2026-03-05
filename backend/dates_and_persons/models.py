from django.db import models


# ========================================
# СПРАВОЧНЫЕ МОДЕЛИ
# ========================================

class Street(models.Model):
    """Улицы Петроградского района"""
    name = models.CharField(max_length=200, verbose_name='Название')

    class Meta:
        ordering = ['name']
        verbose_name = 'Улица'
        verbose_name_plural = 'Улицы'

    def __str__(self) -> str:
        return f"{self.name}"


class Profession(models.Model):
    """Профессии персон"""
    name = models.CharField(max_length=200, verbose_name='Название')

    class Meta:
        ordering = ['name']
        verbose_name = 'Профессия'
        verbose_name_plural = 'Профессии'

    def __str__(self) -> str:
        return f"{self.name}"


class Book(models.Model):
    """Литературные источники"""
    author = models.CharField(max_length=200, verbose_name='Автор')
    title = models.CharField(max_length=200, verbose_name='Название')
    url = models.URLField(max_length=1000, blank=True, verbose_name='Ссылка')
    image = models.ImageField(
        upload_to="books_images",
        blank=True,
        null=True,
        verbose_name='Обложка'
    )

    class Meta:
        ordering = ['author', 'title']
        verbose_name = 'Книга'
        verbose_name_plural = 'Книги'

    def __str__(self) -> str:
        return f"{self.author} — {self.title}"


class Keyword(models.Model):
    """Ключевые слова (теги) для классификации"""
    keyword = models.CharField(max_length=100, unique=True, verbose_name='Тег')

    class Meta:
        ordering = ['keyword']
        verbose_name = 'Тег'
        verbose_name_plural = 'Теги'

    def __str__(self) -> str:
        return f"{self.keyword}"


# ========================================
# ОСНОВНЫЕ МОДЕЛИ
# ========================================

class Event(models.Model):
    """Исторические события"""
    title = models.CharField(max_length=255, verbose_name='Название')
    date = models.DateField(verbose_name='Дата события')

    # ForeignKey к Street
    street = models.ForeignKey(
        Street,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='events',
        verbose_name='Улица'
    )

    description_html = models.TextField(verbose_name='Статья')

    image = models.ImageField(
        upload_to="events_images",
        blank=True,
        null=True,
        verbose_name='Изображение'
    )

    # ========================================
    # Many-to-Many связи
    # ========================================

    persons = models.ManyToManyField(
        'Person',
        through='Person_event',  # существующая таблица
        related_name='events',
        verbose_name='Персоны'
    )

    keywords = models.ManyToManyField(
        Keyword,
        through='Event_keyword',  # существующая таблица
        related_name='events',
        verbose_name='Теги'
    )

    books = models.ManyToManyField(
        Book,
        through='Event_book',  # существующая таблица
        related_name='event_books',  # ← Изменено, чтобы не конфликтовать с Person.books
        verbose_name='Книги'
    )

    class Meta:
        ordering = ['-date']
        verbose_name = 'Событие'
        verbose_name_plural = 'События'
        indexes = [
            models.Index(fields=['date']),
        ]

    def __str__(self) -> str:
        return f"{self.title}"

    @property
    def day(self):
        """Возвращает день месяца из даты события"""
        return self.date.day if self.date else None

    @property
    def month(self):
        """Возвращает номер месяца из даты события"""
        return self.date.month if self.date else None


class Person(models.Model):
    """Выдающиеся личности Петроградского района"""
    last_name = models.CharField(max_length=100, verbose_name='Фамилия')
    first_name = models.CharField(max_length=100, verbose_name='Имя')
    middle_name = models.CharField(max_length=100, default='', blank=True, verbose_name='Отчество')
    birth_date = models.DateField(default=None, null=True, blank=True, verbose_name='Дата рождения')
    death_date = models.DateField(default=None, null=True, blank=True, verbose_name='Дата смерти')
    # street = models.ForeignKey(Street, on_delete=models.CASCADE, default=None, null=True, blank=True, verbose_name='Улица')
    description_html = models.TextField(verbose_name='Краткое описание')
    article_html = models.TextField(max_length=10000, default='', blank=True, verbose_name='Статья')
    image = models.ImageField(upload_to="persons_images", null=True, blank=True, verbose_name='Фотография')

    # ========================================
    # Many-to-Many связи
    # ========================================
    professions = models.ManyToManyField(
        Profession,
        through='Person_profession',
        related_name='persons',
        verbose_name='Профессии'
    )

    streets = models.ManyToManyField(
        Street,
        through='Person_street',
        related_name='persons',
        verbose_name='Улицы'
    )

    books = models.ManyToManyField(
        Book,
        through='Person_book',
        related_name='person_books',
        verbose_name='Книги'
    )

    keywords = models.ManyToManyField(
        Keyword,
        through='Person_keyword',
        related_name='tagged_persons',
        verbose_name='Теги'
    )

    class Meta:
        verbose_name = 'Персона'
        verbose_name_plural = 'Персоны'
        ordering = ['last_name', 'first_name']  # ← ДОБАВЛЕНО: сортировка по ФИО
        indexes = [
            models.Index(fields=['last_name', 'first_name']),  # ← ДОБАВЛЕНО: индекс для поиска
        ]

    def __str__(self):
        # Формируем ФИО, убираем лишние пробелы
        parts = [self.last_name, self.first_name]
        if self.middle_name:
            parts.append(self.middle_name)
        return ' '.join(parts)

    @property
    def full_name(self):
        """Полное имя с отчеством"""
        return str(self)

    @property
    def short_name(self):
        """Фамилия И.О."""
        initials = self.first_name[0] + '.'
        if self.middle_name:
            initials += self.middle_name[0] + '.'
        return f"{self.last_name} {initials}"


# ========================================
# ПРОМЕЖУТОЧНЫЕ МОДЕЛИ (Many-to-Many)
# ========================================

class Person_event(models.Model):
    """Связь Персона ↔ Событие"""
    person = models.ForeignKey(Person, on_delete=models.CASCADE, verbose_name='Персона')
    event = models.ForeignKey(Event, on_delete=models.CASCADE, verbose_name='Событие')

    class Meta:
        verbose_name = 'Связь персоны и события'
        verbose_name_plural = 'Связи персон и событий'
        unique_together = [['person', 'event']]  # ← ДОБАВЛЕНО: уникальность пары


class Person_keyword(models.Model):
    """Связь Персона ↔ Тег"""
    keyword = models.ForeignKey(Keyword, on_delete=models.CASCADE, verbose_name='Тег')
    person = models.ForeignKey(Person, on_delete=models.CASCADE, verbose_name='Персона')

    class Meta:
        verbose_name = 'Тег персоны'
        verbose_name_plural = 'Теги персон'
        unique_together = [['person', 'keyword']]


class Event_keyword(models.Model):
    """Связь Событие ↔ Тег"""
    keyword = models.ForeignKey(Keyword, on_delete=models.CASCADE, verbose_name='Тег')
    event = models.ForeignKey(Event, on_delete=models.CASCADE, verbose_name='Событие')

    class Meta:
        verbose_name = 'Тег события'
        verbose_name_plural = 'Теги событий'
        unique_together = [['event', 'keyword']]


class Person_book(models.Model):
    """Связь Персона ↔ Книга"""
    book = models.ForeignKey(Book, on_delete=models.CASCADE, verbose_name='Книга')
    person = models.ForeignKey(Person, on_delete=models.CASCADE, verbose_name='Персона')
    
    class Meta:
        verbose_name = 'Книга о персоне'
        verbose_name_plural = 'Книги о персонах'
        unique_together = [['person', 'book']]

class Event_book(models.Model):
    """Связь Событие ↔ Книга"""
    book = models.ForeignKey(Book, on_delete=models.CASCADE, verbose_name='Книга')
    event = models.ForeignKey(Event, on_delete=models.CASCADE, verbose_name='Событие')

    class Meta:
        verbose_name = 'Книга о событии'
        verbose_name_plural = 'Книги о событиях'
        unique_together = [['event', 'book']]


class Person_profession(models.Model):
    """Связь Персона ↔ Профессия"""
    profession = models.ForeignKey(Profession, on_delete=models.CASCADE, verbose_name='Профессия')
    person = models.ForeignKey(Person, on_delete=models.CASCADE, verbose_name='Персона')

    class Meta:
        verbose_name = 'Профессия персоны'
        verbose_name_plural = 'Профессии персон'
        unique_together = [['person', 'profession']]


class Person_street(models.Model):
    """Связь Персона ↔ Улица"""
    person = models.ForeignKey(Person, on_delete=models.CASCADE, verbose_name='Персона')
    street = models.ForeignKey(Street, on_delete=models.CASCADE, verbose_name='Улица')


    class Meta:
        verbose_name = 'Улица, связанная с персоной'
        verbose_name_plural = 'Улицы, связанные с персонами'
        unique_together = [['person', 'street']]


# class Event_street(models.Model):
#     event_id = models.ForeignKey(Event, on_delete=models.CASCADE)
#     street_id = models.ForeignKey(Street, on_delete=models.CASCADE, related_name='event_streets')
#
#     class Meta:
#         verbose_name = 'Событие'
#         verbose_name = 'События'

