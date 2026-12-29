from django.contrib import admin
from .models import Repair, RepairStatusHistory

admin.site.register(Repair)
admin.site.register(RepairStatusHistory)