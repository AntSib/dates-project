from django.conf import settings

MONTHS = settings.MONTHS
ALPHABET = settings.ALPHABET

def variable_to_context(request):
    return {
        'menu_titles': {
            'События': 'events_view',
            'Персоны': 'persons_view',
        },
        'months': MONTHS,
        'week_days': ['Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб', 'Вс'],
        'alphabet': ALPHABET,
    }
 # удалить файл, файл добавлял переменные в контекст Django Templates. Для Next.js он не нужен.