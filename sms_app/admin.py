from django.contrib import admin
from django.contrib.auth.models import User
from .models import *
from django.apps import apps

app_models = apps.get_app_config('sms_app').get_models()

for model in app_models:
    admin.site.register(model)
