from django.contrib import admin
from .models import LoanApplication


@admin.register(LoanApplication)
class LoanApplicationAdmin(admin.ModelAdmin):
    list_display = ("ref", "full_name", "phone", "loan_type", "amount_requested", "total_payable", "status", "created")
    list_filter = ("status", "loan_type")
    list_editable = ("status",)
    search_fields = ("full_name", "phone")
    readonly_fields = ("data", "created")
