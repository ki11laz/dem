from django.contrib import admin
from .models import User, Request, Feedback

admin.site.register(User)
admin.site.register(Request)
admin.site.register(Feedback)
