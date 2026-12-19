from django import forms
from .models import Invoice

class InvoiceForm(forms.ModelForm):
    class Meta:
        model = Invoice
        fields = ['cusomer_name', 'invoice_number', 'amount','is_paid']

        