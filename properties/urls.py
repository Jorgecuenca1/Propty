from django.urls import path
from . import views

app_name = 'properties'

urlpatterns = [
    path('', views.property_list, name='property_list'),
    path('detail/<slug:slug>/', views.property_detail, name='property_detail'),
    path('inquiry/<slug:slug>/', views.property_inquiry, name='property_inquiry'),
    path('category/<slug:slug>/', views.category_properties, name='category_properties'),
    path('my-properties/', views.my_properties, name='my_properties'),
    path('inquiries/', views.property_inquiries, name='property_inquiries'),
]