from django.contrib import admin
from .models import Rank
class TaskAdmin(admin.ModelAdmin):
    list_display=('name','amount','number')
# Register your models here.
admin.site.register(Rank,TaskAdmin)
