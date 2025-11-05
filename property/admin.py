from django.contrib import admin

from .models import Flat


@admin.register(Flat)
class FlatAdmin(admin.ModelAdmin):
    search_fields = ('town', 'address', 'owner')
    list_display = ('town', 'address', 'owner', 'price')
    list_filter = ('town', 'rooms_number')
