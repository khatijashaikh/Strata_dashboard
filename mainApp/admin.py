from django.contrib import admin
from .models import ProgramForm

@admin.register(ProgramForm)
class ProgramFormAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'message')
