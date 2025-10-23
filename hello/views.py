from django.shortcuts import render
from django.template.response import TemplateResponse
from datetime import datetime

def index(request):
    # Передача различных данных в шаблон
    data = {
        'user': {'name': 'том', 'age': 25},  # имя с маленькой буквы для демонстрации capfirst
        'address': ('Абрикосовая', 23, 45),
        'langs': ['Python', 'JavaScript', 'Java', 'C#'],
        'message': 'Изучение Django',
        'number': 123.456789,
    }
    return render(request, "index.html", context=data)

def about(request):
    return render(request, "about.html")

def contact(request):
    return render(request, "contact.html")

def products(request):
    products_data = [
        {'name': 'Ноутбук', 'price': 49999.99, 'in_stock': True},
        {'name': 'Мышь', 'price': 1499.50, 'in_stock': True},
        {'name': 'Клавиатура', 'price': 2999.00, 'in_stock': False},
        {'name': 'Монитор', 'price': 15999.75, 'in_stock': True},
    ]
    return render(request, "products.html", context={'products': products_data})

def template_response_example(request):
    # Пример использования TemplateResponse
    data = {
        'user': {'name': 'Alice', 'age': 30},
        'langs': ['Python', 'Django', 'HTML/CSS'],
    }
    return TemplateResponse(request, "index.html", data)