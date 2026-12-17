from django.contrib import admin
from .models import News, Problem


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ("id", "name")


@admin.register(Problem)
class ProblemAdmin(admin.ModelAdmin):
    list_display = ("id", "name")