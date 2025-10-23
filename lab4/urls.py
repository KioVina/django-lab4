from django.contrib import admin
from django.urls import path
from django.views.generic import TemplateView
from hello import views

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Функциональные представления
    path('', views.index, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('products/', views.products, name='products'),
    
    # TemplateView (без создания представлений)
    path('template-view/', TemplateView.as_view(template_name="about.html")),
    path('template-with-data/', 
         TemplateView.as_view(
             template_name="about.html",
             extra_context={"header": "Данные через TemplateView", "message": "Это работает!"}
         )),
]