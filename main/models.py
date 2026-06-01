from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator


class User(AbstractUser):
    full_name = models.CharField(max_length=255)
    birth_date = models.DateField()
    phone = models.CharField(max_length=16, validators=[RegexValidator(r'^8\(\d{3}\)\d{3}-\d{2}-\d{2}$')])

    REQUIRED_FIELDS = ['email', 'full_name', 'birth_date', 'phone']


class Request(models.Model):
    STATUS = [
        ('Новая', 'Новая'),
        ('Идет обучение', 'Идет обучение'),
        ('Обучение завершено', 'Обучение завершено'),
    ]
    TRANSPORT = [
        ('автобус', 'Автобус'),
        ('электробус', 'Электробус'),
        ('трамвай', 'Трамвай'),
    ]
    PAYMENT = [('наличные', 'Наличные'), ('карта', 'Карта'), ('онлайн', 'Онлайн')]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    transport = models.CharField(max_length=50, choices=TRANSPORT)
    date = models.DateField()
    payment = models.CharField(max_length=50, choices=PAYMENT)
    status = models.CharField(max_length=50, choices=STATUS, default='Новая')
    created = models.DateTimeField(auto_now_add=True)


class Feedback(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    request = models.ForeignKey(Request, on_delete=models.CASCADE)
    message = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
