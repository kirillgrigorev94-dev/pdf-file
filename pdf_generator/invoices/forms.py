from django import forms

class InvoiceForm(forms.Form):
    
    invoice_number = forms.IntegerField(label="Номер счета", initial=101)
    sender_name = forms.CharField(label="Исполнитель (Компания/ФИО)", max_length=150)
    client_name = forms.CharField(label="Заказчик (Компания/ФИО)", max_length=150)
    client_email = forms.EmailField(label="Email заказчика")
    item_name = forms.CharField(label="Наименование услуги", max_length=200)
    item_quantity = forms.IntegerField(label="Количество", min_value=1, initial=1)
    
    # Цена: максимум 10 цифр всего, 2 после запятой (например, 99999999.99)
    item_price = forms.DecimalField(
        label="Цена за единицу (руб.)",
        max_digits=10,
        decimal_places=2,
        min_value=0
    )