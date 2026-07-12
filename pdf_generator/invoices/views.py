import datetime
import os
from django.shortcuts import render
from django.http import HttpResponse
from django.template.loader import render_to_string
from weasyprint import HTML
from .forms import InvoiceForm
from .utils import get_pdf_save_path # Подключаем утилиту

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
                pdf_bytes = html.write_pdf()
            except Exception as e:
                # В реальном проекте лучше логировать ошибку
                return render(request, 'invoices/form.html', {
                    'form': form,
                    'error': f'Ошибка генерации PDF: {e}'
                })
            
            # Получаем путь для сохранения    
            file_path, folder_path, timestamp = get_pdf_save_path()
            
            # Сохраняем файл на диск
            with open(file_path, 'wb') as f:
                f.write(pdf_bytes)
            
            # Формируем ответ для скачивания пользователем    
            response = HttpResponse(pdf_bytes, content_type='application/pdf')
            response['Content-Disposition'] = f'attachment; filename="invoice_{timestamp}.pdf"'
            return response
    else:
        form = InvoiceForm()
        
    return render(request, 'invoices/form.html', {'form': form})