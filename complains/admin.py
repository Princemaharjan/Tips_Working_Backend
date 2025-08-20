from django.contrib import admin
from .models import Complains, Tip

# Register your models here.
admin.site.register(Complains)

@admin.register(Tip)
class TipAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at', 'updated_at')
    search_fields = ('title', 'content')
    list_filter = ('created_at', 'updated_at')
    date_hierarchy = 'created_at'