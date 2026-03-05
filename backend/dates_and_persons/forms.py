from tabnanny import verbose
from django import forms
from django.contrib import admin

from .models import * 


INPUT_ATTRS = {'size': '100'}
TEXTAREA_ATTRS = {
    'rows': 10, 
    'cols': 100
    }

# class Search_Date_Form(forms.Form):
#     search_date = forms.DateField()
#
# class Search_Title_Form(forms.Form):
#     search_title = forms.CharField()
#
# class Search_Person_Name_Form(forms.Form):
#     search_name = forms.CharField()



# ========================================
# PERSON ADMIN
# ========================================

class Person_Model_Form(forms.ModelForm):
    first_name = forms.CharField(widget=forms.TextInput(attrs=INPUT_ATTRS), label='Имя')
    middle_name = forms.CharField(widget=forms.TextInput(attrs=INPUT_ATTRS), required=False, label='Отчество')
    last_name = forms.CharField(widget=forms.TextInput(attrs=INPUT_ATTRS), label='Фамилия')
    description_html = forms.CharField(widget=forms.Textarea(TEXTAREA_ATTRS), label='Краткое описание')
    article_html = forms.CharField(widget=forms.Textarea(TEXTAREA_ATTRS), required=False, label='Статья')

    class Meta:
        model = Person
        fields = '__all__'
        exclude = ('professions', 'streets', 'books', 'keywords')


class Person_Books_Admin_Inline(admin.TabularInline):
    model = Person_book


class Person_Keywords_Admin_Inline(admin.TabularInline):
    model = Person_keyword


class Person_profession_Admin_Inline(admin.TabularInline):
    model = Person_profession


class Person_Events_Admin_Inline(admin.TabularInline):
    model = Person_event

    verbose_name = 'Событие'
    verbose_name_plural = 'События'


class Person_Streets_Admin_Inline(admin.TabularInline):
    model = Person_street

    verbose_name = 'Улица, связанная с персоной'
    verbose_name_plural = 'Улицы, связанные с персоной'


class Person_Admin(admin.ModelAdmin):
    form = Person_Model_Form
    ordering = ('last_name', 'first_name', 'middle_name')
    list_display = ('__str__', 'birth_date', 'death_date')
    list_per_page = 20
    inlines = (
        Person_profession_Admin_Inline, 
        Person_Keywords_Admin_Inline, 
        Person_Events_Admin_Inline, 
        Person_Books_Admin_Inline,
        Person_Streets_Admin_Inline
    )
    search_fields = ('last_name', 'first_name')  # вверху строка поиска


# ========================================
# EVENT ADMIN
# ========================================

class Event_Model_Form(forms.ModelForm):
    title = forms.CharField(widget=forms.TextInput(attrs=INPUT_ATTRS), label='Название')
    description_html = forms.CharField(widget=forms.Textarea(TEXTAREA_ATTRS), label='Статья')

    class Meta:
        model = Event
        fields = '__all__'
        exclude = ('persons', 'keywords', 'books')

class Event_Books_Admin_Inline(admin.TabularInline):
    model = Event_book


class Event_Keywords_Admin_Inline(admin.TabularInline):
    model = Event_keyword


class Events_Person_Admin_Inline(admin.TabularInline):
    model = Person_event

    verbose_name = 'Персона'
    verbose_name_plural = 'Персоны'


class Event_Admin(admin.ModelAdmin):
    form = Event_Model_Form
    ordering = ('-date', 'title', )
    list_display = ('__str__', 'date')
    list_per_page = 20
    inlines = (Event_Keywords_Admin_Inline, Events_Person_Admin_Inline, Event_Books_Admin_Inline)


# ========================================
# BOOK ADMIN
# ========================================

class Book_Model_Form(forms.ModelForm):
    author = forms.CharField(widget=forms.TextInput(attrs=INPUT_ATTRS), label='Автор')
    title = forms.CharField(widget=forms.TextInput(attrs=INPUT_ATTRS), label='Название')
    url = forms.URLField(
        widget=forms.URLInput(attrs=INPUT_ATTRS),
        required=False,
        label='Ссылка')

    class Meta:
        model = Book
        fields = '__all__'


class Book_Admin(admin.ModelAdmin):
    form = Book_Model_Form
    ordering = ('author', 'title', )
    list_per_page = 20


# ========================================
# PROFESSION ADMIN
# ========================================

class Profession_Model_Form(forms.ModelForm):
    name = forms.CharField(widget=forms.TextInput(attrs=INPUT_ATTRS), label='Профессия')

    class Meta:
        model = Profession
        fields = '__all__'


class Profession_Admin(admin.ModelAdmin):
    form = Profession_Model_Form
    ordering = ('name', )
    list_per_page = 20


# ========================================
# KEYWORD ADMIN
# ========================================

class Keyword_Model_Form(forms.ModelForm):
    keyword = forms.CharField(widget=forms.TextInput(attrs=INPUT_ATTRS), label='Тег')

    class Meta:
        model = Keyword
        fields = '__all__'


class Keyword_Admin(admin.ModelAdmin):
    form = Keyword_Model_Form
    ordering = ('keyword', )
    list_per_page = 20


# ========================================
# STREET ADMIN
# ========================================

class Street_Model_Form(forms.ModelForm):
    name = forms.CharField(widget=forms.TextInput(attrs=INPUT_ATTRS), label='Улица')

    class Meta:
        model = Street
        fields = '__all__'


class Street_Admin(admin.ModelAdmin):
    form = Street_Model_Form
    ordering = ('name', )
    list_per_page = 20
