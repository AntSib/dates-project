from django.contrib import admin

from .models import *
from .forms import * 

admin.site.register(Book, Book_Admin)
admin.site.register(Event, Event_Admin)
admin.site.register(Person, Person_Admin)
admin.site.register(Street, Street_Admin)
admin.site.register(Profession, Profession_Admin)
admin.site.register(Keyword, Keyword_Admin)


