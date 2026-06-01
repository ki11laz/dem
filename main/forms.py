import re
from datetime import datetime
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.core.validators import RegexValidator
from .models import User, Request, Feedback


def parse_date(value):
    m = re.match(r'^(\d{2})\.(\d{2})\.(\d{4})$', value.strip())
    if not m:
        raise forms.ValidationError('Введите дату как ДД.ММ.ГГГГ')
    try:
        return datetime(int(m.group(3)), int(m.group(2)), int(m.group(1))).date()
    except ValueError:
        raise forms.ValidationError('Некорректная дата')


class SignUpForm(UserCreationForm):
    username = forms.CharField(min_length=6, label='Логин')
    password1 = forms.CharField(min_length=8, widget=forms.PasswordInput, label='Пароль')
    full_name = forms.CharField(label='ФИО', validators=[RegexValidator(r'^[А-Яа-яЁё\s]+$')])
    birth_date = forms.CharField(label='Дата рождения', widget=forms.TextInput(attrs={'placeholder': 'ДД.ММ.ГГГГ'}))
    phone = forms.CharField(max_length=16, validators=[RegexValidator(r'^8\(\d{3}\)\d{3}-\d{2}-\d{2}$')], label='Телефон')
    email = forms.EmailField(label='Email')

    class Meta:
        model = User
        fields = ['username', 'password1', 'password2', 'full_name', 'birth_date', 'phone', 'email']

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if not username.isalnum():
            raise forms.ValidationError('Логин должен содержать только латиницу и цифры')
        return username

    def clean_birth_date(self):
        return parse_date(self.cleaned_data['birth_date'])

    def save(self, commit=True):
        user = super().save(commit=False)
        user.full_name = self.cleaned_data['full_name']
        user.birth_date = self.cleaned_data['birth_date']
        user.phone = self.cleaned_data['phone']
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user


class RequestForm(forms.ModelForm):
    date = forms.CharField(label='Дата начала обучения', widget=forms.TextInput(attrs={'placeholder': 'ДД.ММ.ГГГГ'}))

    class Meta:
        model = Request
        fields = ['date', 'transport', 'payment']

    def clean_date(self):
        return parse_date(self.cleaned_data['date'])


class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['message']
        widgets = {'message': forms.Textarea(attrs={'rows': 3})}
