from django.contrib import admin
from .models import *
# from main.models import *
from main.admin import *
from django.contrib.auth.models import User, Group

# admin.site.unregister([User, Group])


@admin.register(Season)
class AdminSeason(admin.ModelAdmin):
    list_display = ('id', 'name')
    list_editable = ('name',)
    search_fields = ('name',)


class SeasonInline(admin.StackedInline):
    model = Season
    extra = 1


@admin.register(Transfer)
class AdminTransfer(admin.ModelAdmin):
    list_display = ('id', 'player', 'old_club', 'new_club', 'season', 'date', 'price', 'price_tft',)
    list_editable = ('date', 'price', 'price_tft',)
    search_fields = ('player', 'season', 'old_club', 'new_club',)


class TrasnferInline(admin.StackedInline):
    model = Transfer
    extra = 1
