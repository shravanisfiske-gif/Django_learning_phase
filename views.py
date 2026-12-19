from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse, request
from django.views.generic import TemplateView
from .models import Invoice
from .forms import InvoiceForm
from django.shortcuts import render , redirect

def add_invoice(request):
    if request.method =='POST':
        form =InvoiceForm(request.POST)
        if form.is_valid():
            return redirect('all_invoices')
        else:
            form= InvoiceForm()

        data ={
            'form':form
        }
    return render (request,'invoices/add_invoice.html',data)

#create 
def create_invoice(request):
    Invoice.objects.create(
        customer_name ='Rajesh Deshmukh',
        invoice_number = 'INV-105',
        amount =28000,
        is_paid=False,

    )
    return render(request, 'invoices/create_invoice.html', {'invoice': Invoice.objects.all()})

#fetch
def show_one_invoices(request):
    invoice=Invoice.objects.get(invoice_number='INV-103')

    data={
        'invoice': invoice
    }
    return render(request, 'invoices/Show_one_invoice.html', data)

#filter

def show_unpaid_invoices(request):

    unpaid_invoices = Invoice.objects.filter(
        is_paid=False
    ).order_by('invoice_number', '-id')

    unique_invoices = {}

    for invoice in unpaid_invoices:
        if invoice.invoice_number not in unique_invoices:
            unique_invoices[invoice.invoice_number] = invoice

    unpaid_invoices = unique_invoices.values()

    return render(
        request,
        'invoices/unpaid.html',
        {'unpaid_invoices': unpaid_invoices}
    )

#update

def show_as_marked_paid(request):
    Invoice.objects.filter(invoice_number = 'INV-103').update(is_paid=True)
    all_invoices = Invoice.objects.filter(is_paid =False)

    data ={
        'all_invoices' : all_invoices

    }
    return render(request,'invoices/invoice_list.html',data)

def show_invoices(request):

    invoices = Invoice.objects.order_by('invoice_number', '-id')

    unique_invoices = {}

    for invoice in invoices:
        if invoice.invoice_number not in unique_invoices:
            unique_invoices[invoice.invoice_number] = invoice

    invoices = unique_invoices.values()

    return render(
        request,
        'invoices/invoice_list.html',
        {'invoices': invoices}
    )

class HomePageView(TemplateView):
    template_name= 'invoices/home.html'

def cust_name(request):
    All_cust=[
        {'name' : 'Pankaj', 'number': 1},
        {'name' : 'Rahul', 'number': 2},
        {'name' : 'Neha', 'number': 3},
        {'name' : 'Mahesh', 'number': 4},
        {'name' : 'Rajesh', 'number': 5},
    ]
    return render(request,'invoices/cust_name.html',{'All_cust' : All_cust})

def cust_occupation(request):
    All_Occupation =[

        {'number':1, 'name': 'Pankaj', 'occupation': 'Software Engineer'},
        {'number':2, 'name': 'Rahul', 'occupation': 'Doctor'},
        {'number':3, 'name': 'Neha', 'occupation': 'Teacher'},
        {'number':4, 'name': 'Mahesh', 'occupation': 'Engineer'},
        {'number':5, 'name': 'Rajesh', 'occupation': 'Lawyer'},
    

    ]
    return render(request,'invoices/cust_occupation.html',{'All_Occupation' : All_Occupation})