# dates

Проект «Памятные даты Петроградской стороны». Текущий адрес: <https://dates.pr-cbs.ru>

- Одна из задач по конфигурированию nginx (сжатие) <https://fastfox.pro/blog/tutorials/nginx-apache-gzip-brotli-compression/>
- Настройка сертификатов let's encrypt
- 

## **Запуск бэкенда (Django)**

В папке бэкенда активировать виртуальное окружение

```
.\venv\Scripts\activate
```

### **Запустите сервер Django**

```
python manage.py runserver
```

сервер будет доступен по адресу <http://127.0.0.1:8000>

## **Запуск фронтенда (Next.js)**

В папке фронтенда установить зависимости **(один раз)**

```
npm install
```

это создаст папку  `node_modules` и установит все пакеты из `package.json`

### **Запустите фронтенд**

```
npm run dev
```

Фронтенд будет доступен по адресу: <http://localhost:3000>