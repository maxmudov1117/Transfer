from django.contrib import admin
from main.models import *
from django.contrib.auth.models import User, Group

admin.site.unregister([User, Group])


@admin.register(Country)
class AdminCountry(admin.ModelAdmin):
    list_display = ('id', 'name',)
    list_display_links = ('id',)
    search_fields = ('name',)
    list_editable = ('name',)


class CountryInline(admin.StackedInline):
    model = Country
    extra = 1


@admin.register(Player)
class AdminPlayer(admin.ModelAdmin):
    list_display = ('id', 'name', 'position', 'number', 'club', 'age', 'price', 'nation',)
    list_display_links = ('id',)
    list_editable = ('name',)
    search_fields = ('name', 'club', 'nation')
    list_filter = ('club', 'age',)
    ordering = ('number',)


class PlayerInline(admin.StackedInline):
    model = Player
    extra = 1


@admin.register(Club)
class AdminClub(admin.ModelAdmin):
    list_display = ('id', 'name', 'country', 'logo', 'president', 'coach', 'found_date',)
    list_editable = ('name', 'country')
    search_fields = ('name', 'country')


class ClubInline(admin.StackedInline):
    model = Club
    extra = 1
