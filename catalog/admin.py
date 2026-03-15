from django.contrib import admin
from .models import Medicine, Herb


@admin.register(Medicine)
class MedicineAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'manufacturer')
    search_fields = ('name', 'category')


@admin.register(Herb)
class HerbAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'origin')
    search_fields = ('name', 'category')
