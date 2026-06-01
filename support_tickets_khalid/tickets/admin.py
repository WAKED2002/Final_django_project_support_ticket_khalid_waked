from django.contrib import admin
from .models import Ticket, Category


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'user']
    search_fields = ['name']


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ['title', 'status', 'priority', 'category', 'user', 'created_at']  # ADDED priority
    list_filter = ['status', 'priority', 'created_at']  # ADDED priority filter
    search_fields = ['title', 'description']
    readonly_fields = ['created_at', 'updated_at']