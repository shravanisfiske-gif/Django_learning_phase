from django.contrib import admin

# Register your models here.
from .models import Invoice
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ['customer_name', 'invoice_number', 'amount', 'date_created', 'is_paid']
    search_fields = ['customer_name', 'invoice_number']

list_filter = ['is_paid', 'date_created']
ordering = ['date_created']


admin.site.register(Invoice, InvoiceAdmin)
