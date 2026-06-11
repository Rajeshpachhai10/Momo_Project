from django.contrib import admin
from .models import Category
from .models import Momo


# Register your models here.
admin.site.register(Category)

@admin.register(Momo)
class MomoAdmin(admin.ModelAdmin):
    list_display=["id" ,"title" ,"desc" ,"price" ,"image"]