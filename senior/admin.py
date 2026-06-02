from django.contrib import admin
from .models import Senior

class seniorAdmin(admin.ModelAdmin):
    list_display=['idnumber','fullname','address','birthplace','dateofbirth','sex','dateissue','photo','signature']
    search_fields=['idnumber','fullname','address','birthplace']
    list_editable=['fullname','address','birthplace','dateofbirth','sex','dateissue','photo','signature']
admin.site.register(Senior,seniorAdmin)
