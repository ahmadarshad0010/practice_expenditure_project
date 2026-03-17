from django.contrib import admin
from expenses.models import (Expenses)

@admin.register(Expenses)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ['user','amount']