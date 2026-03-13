from django.contrib import admin
from . import models
# Register your models here.

admin.site.register(models.CustomUser)
admin.site.register(models.Posts)
admin.site.register(models.Contract)
admin.site.register(models.FeedBack)
admin.site.register(models.Owner)
admin.site.register(models.Property)
admin.site.register(models.PropertyInspection)
admin.site.register(models.PropertyViewing)
admin.site.register(models.Team)
