import datetime
from django.shortcuts import render
from django.http import HttpResponse
from django.template.loader import render_to_string
from weasyprint import HTML
from .forms import InvoiceForm

def generate_invoice_view(request):
    if request.method == 'POST':
        form = InvoiceForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            total_amount = data['item_quantity'] * data['item_price']

            context = {
                'invoice_number': data['invoice_number'],
                'date': datetime.date.today().strftime('%d.%m.%Y'),
                'sender_name': data['sender_name'],
                'client_name': data['client_name'],
                'item_name': data['item_name'],
                'item_quantity': data['item_quantity'],
                'item_price': data['item_price'],
                'total_amount': total_amount,
            }

            html_string = render_to_string('invoices/invoice_template.html', context)

            try:
                html = HTML(string=html_string)
                pdf_file = html.write_pdf()
            except Exception as e:
                # В реальном проекте лучше логировать ошибку
                return render(request, 'invoices/form.html', {
                    'form': form,
                    'error': f'Ошибка генерации PDF: {e}'
                })
                
            response = HttpResponse(pdf_file, content_type='application/pdf')
            response['Content-Disposition'] = f'attachment; filename="invoice_{data["invoice_number"]}.pdf"'
            return response
    else:
        form = InvoiceForm()
        
    return render(request, 'invoices/form.html', {'form': form})