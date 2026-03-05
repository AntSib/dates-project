from django.contrib import admin
from django.urls import path, include, re_path

from django.conf import settings
from django.conf.urls.static import static

from rest_framework import routers
from rest_framework.authtoken.views import obtain_auth_token

from dates_and_persons.views import *


# Создаем роутер для REST API v1
router = routers.DefaultRouter()


# Справочники
router.register(r'street', StreetRestFrameworkView)
router.register(r'profession', ProfessionRestFrameworkView)
router.register(r'book', BookRestFrameworkView)
router.register(r'keyword', KeywordRestFrameworkView)

# Основные модели
router.register(r'event', EventRestFrameworkView)
router.register(r'person', PersonRestFrameworkView)

# Промежуточные таблицы (Many-to-Many)
router.register(r'event-book', EventBookRestFrameworkView)
router.register(r'person-event', PersonEventRestFrameworkView)
router.register(r'person-keyword', PersonKeywordRestFrameworkView)
router.register(r'event-keyword', EventKeywordRestFrameworkView)
router.register(r'person-book', PersonBookRestFrameworkView)
router.register(r'person-profession', PersonProfessionRestFrameworkView)
router.register(r'person-street', PersonStreetRestFrameworkView)


urlpatterns = [
    # # EVENTS
    # path('', events, name='events_view' ),
    # path('events/', events, name='events_view'),
    # path('events/date=<date>', events, name='events_view'),
    # path('events/get_date', get_date_events, name='get_date_events'),
    # path('events/get_title', get_title_events, name='get_title_events'),
    # path('events/title=<title>', events, name='events_view'),
    # path('events/keywords', events_keywords, name='events_keywords_view'),
    # path('events/keyword=<int:keyword_id>', events, name='events_view'),
    # path('events/streets', events_streets, name='events_streets_view'),
    # path('events/street=<int:street_id>', events, name='events_view'),
    # path('events/previous_month_from_<date>', get_previous_month, name='previous_month_calendar_view'),
    # path('events/next_month_from_<date>', get_next_month, name='next_month_calendar_view'),
    #
    # path('event/<int:id>', event, name='event_view'),
    #
    # # PERSONS
    # path('persons/', persons, name='persons_view'),
    # path('persons/letter=<str:letter>', persons, name='persons_view'),
    # path('persons/name=<name>', persons, name='persons_view'),
    # path('persons/get_name', get_name_persons, name='get_name_persons'),
    # path('persons/professions', persons_professions, name='persons_professions_view'),
    # path('persons/profession=<int:profession_id>', persons, name='persons_view'),
    # path('persons/keywords', persons_keywords, name='persons_keywords_view'),
    # path('persons/keyword=<int:keyword_id>', persons, name='persons_view'),
    # path('persons/streets', persons_streets, name='persons_streets_view'),
    # path('persons/street=<int:street_id>', persons, name='persons_view'),
    #
    # path('person/<int:id>', person, name='person_view'),

    # REST API v1
    path('api/v1/', include(router.urls)),

    # Аутентификация
    path('api/v1/auth/login/', obtain_auth_token, name='api_login'),

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)