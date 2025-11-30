from django.contrib import admin
from .models import Host


@admin.register(Host)
class HostAdmin(admin.ModelAdmin):
    list_display = ("hostname", "ip", "cpu", "mem", "disk", "desc")
    search_fields = ("hostname", "ip", "cpu", "mem", "disk")
    list_filter = ("cpu", "mem")
