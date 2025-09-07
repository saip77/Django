### Learning Django with a project

> Step 1: Check Django version

```
django-admin --version
```

If note installed, then install it using

```
pip install django
```

> Step 2: Create a project

```
django-admin startproject demo
```

> Step 3: Understand the project structure

```
tree demo
demo
├── demo
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── manage.py
└── requirements.txt

3 directories, 5 files
```

init.py -> tells Python to treat this directory as a Python package
asgi.py and wsgi.py -> special configuration files, these allow Django to communicate with the web server
settings.py -> contains all the settings for the project
urls.py -> contains all the URLs for the project
manage.py -> contains the commands for the project and acts as a command line interface

> Step 4: Create a new app

```
cd demo
python manage.py startapp myapp
```

> Step 5: Link the app to the Django project

Go to the demo folder and open the settings.py file

Add the following line to the end of the file

```
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'myapp',
]
```
> Step 6: Understand the project structure

``` 
tree myapp
myapp
├── __init__.py
├── admin.py
├── apps.py
├── models.py
├── tests.py
├── views.py
└── views.py

7 directories, 9 files
```
__init__.py -> tells Python to treat this directory as a Python package
admin.py -> allows us to register database models so that we can view them in the admin panel
apps.py -> contains the configuration for the app
models.py -> contains the models for the app
tests.py -> contains the tests for the app
views.py -> we can create different views or routes so that we can access the app
```