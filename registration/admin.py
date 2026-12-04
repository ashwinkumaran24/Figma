from django.contrib import admin
from .models import EventRegistration

@admin.register(EventRegistration)
class EventRegistrationAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "phone", "event", "registered_at")
    list_filter = ("event", "registered_at")
    search_fields = ("name", "email", "phone")
