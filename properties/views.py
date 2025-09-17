# -*- coding: utf-8 -*-
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from django.http import JsonResponse
from .models import Property, PropertyImage, PropertyInquiry
from categories.models import Category


def home(request):
    featured_properties = Property.objects.filter(
        is_featured=True,
        status='DISPONIBLE'
    ).select_related('category', 'owner')[:6]

    categories = Category.objects.filter(active=True)
    recent_properties = Property.objects.filter(
        status='DISPONIBLE'
    ).select_related('category', 'owner')[:8]

    context = {
        'featured_properties': featured_properties,
        'categories': categories,
        'recent_properties': recent_properties,
    }
    return render(request, 'properties/home.html', context)


def property_list(request):
    properties = Property.objects.filter(status='DISPONIBLE').select_related('category', 'owner')

    # Filtros
    category_id = request.GET.get('category')
    city = request.GET.get('city')
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    transaction_type = request.GET.get('transaction_type')
    search = request.GET.get('search')

    if category_id:
        properties = properties.filter(category_id=category_id)

    if city:
        properties = properties.filter(city__icontains=city)

    if min_price:
        properties = properties.filter(price__gte=min_price)

    if max_price:
        properties = properties.filter(price__lte=max_price)

    if transaction_type:
        properties = properties.filter(transaction_type=transaction_type)

    if search:
        properties = properties.filter(
            Q(title__icontains=search) |
            Q(description__icontains=search) |
            Q(address__icontains=search) |
            Q(city__icontains=search)
        )

    # Paginacion
    paginator = Paginator(properties, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    categories = Category.objects.filter(active=True)
    cities = Property.objects.values_list('city', flat=True).distinct()

    context = {
        'page_obj': page_obj,
        'categories': categories,
        'cities': cities,
        'current_filters': request.GET,
    }
    return render(request, 'properties/property_list.html', context)


def property_detail(request, slug):
    property_obj = get_object_or_404(
        Property.objects.select_related('category', 'owner'),
        slug=slug,
        status='DISPONIBLE'
    )

    images = property_obj.images.all().order_by('order')
    related_properties = Property.objects.filter(
        category=property_obj.category,
        status='DISPONIBLE'
    ).exclude(id=property_obj.id)[:4]

    context = {
        'property': property_obj,
        'images': images,
        'related_properties': related_properties,
    }
    return render(request, 'properties/property_detail.html', context)


def property_inquiry(request, slug):
    if request.method == 'POST':
        property_obj = get_object_or_404(Property, slug=slug)

        inquiry = PropertyInquiry(
            property=property_obj,
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            message=request.POST.get('message')
        )
        inquiry.save()

        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({'success': True, 'message': 'Consulta enviada exitosamente'})

        messages.success(request, 'Tu consulta ha sido enviada exitosamente. Te contactaremos pronto.')
        return redirect('properties:property_detail', slug=slug)

    return JsonResponse({'success': False, 'message': 'Metodo no permitido'})


def category_properties(request, slug):
    category = get_object_or_404(Category, slug=slug, active=True)
    properties = Property.objects.filter(
        category=category,
        status='DISPONIBLE'
    ).select_related('owner')

    # Paginacion
    paginator = Paginator(properties, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'category': category,
        'page_obj': page_obj,
    }
    return render(request, 'properties/category_properties.html', context)


@login_required
def dashboard(request):
    if request.user.user_type == 'ADMIN':
        user_properties = Property.objects.all().select_related('category')
        total_inquiries = PropertyInquiry.objects.count()
    else:
        user_properties = Property.objects.filter(owner=request.user).select_related('category')
        total_inquiries = PropertyInquiry.objects.filter(property__owner=request.user).count()

    context = {
        'user_properties': user_properties,
        'total_properties': user_properties.count(),
        'total_inquiries': total_inquiries,
    }
    return render(request, 'properties/dashboard.html', context)


@login_required
def my_properties(request):
    if request.user.user_type == 'ADMIN':
        properties = Property.objects.all().select_related('category', 'owner')
    else:
        properties = Property.objects.filter(owner=request.user).select_related('category')

    # Paginacion
    paginator = Paginator(properties, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
    }
    return render(request, 'properties/my_properties.html', context)


@login_required
def property_inquiries(request):
    if request.user.user_type == 'ADMIN':
        inquiries = PropertyInquiry.objects.all().select_related('property')
    else:
        inquiries = PropertyInquiry.objects.filter(
            property__owner=request.user
        ).select_related('property')

    # Paginacion
    paginator = Paginator(inquiries, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
    }
    return render(request, 'properties/property_inquiries.html', context)