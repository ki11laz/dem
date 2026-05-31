from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator


class User(AbstractUser):
    full_name = models.CharField(max_length=255)
    phone = models.CharField(max_length=16, validators=[RegexValidator(r'^8\(\d{3}\)\d{3}-\d{2}-\d{2}$')])


class Request(models.Model):
    STATUS = [('Новая', 'Новая'), ('В обработке', 'В обработке'), ('Завершена', 'Завершена')]
    PAYMENT = [('наличные', 'Наличные'), ('карта', 'Карта'), ('онлайн', 'Онлайн')]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    course = models.CharField(max_length=200)
    date = models.DateField()
    payment = models.CharField(max_length=50, choices=PAYMENT)
    status = models.CharField(max_length=50, choices=STATUS, default='Новая')
    created = models.DateTimeField(auto_now_add=True)


class Feedback(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    request = models.ForeignKey(Request, on_delete=models.CASCADE)
    message = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
