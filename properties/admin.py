# -*- coding: utf-8 -*-
from django.contrib import admin
from .models import Property, PropertyImage, PropertyFeature, PropertyFeatureAssignment, PropertyInquiry


class PropertyImageInline(admin.TabularInline):
    model = PropertyImage
    extra = 1


class PropertyFeatureAssignmentInline(admin.TabularInline):
    model = PropertyFeatureAssignment
    extra = 1


@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'owner', 'city', 'price', 'status', 'is_featured', 'created_at']
    list_filter = ['category', 'status', 'transaction_type', 'is_featured', 'city', 'created_at']
    search_fields = ['title', 'description', 'address', 'city', 'owner__username']
    list_editable = ['status', 'is_featured']

    inlines = [PropertyImageInline, PropertyFeatureAssignmentInline]

    fieldsets = (
        ('Informacion Basica', {
            'fields': ('title', 'description', 'category', 'owner', 'slug')
        }),
        ('Ubicacion', {
            'fields': ('address', 'city', 'department', 'neighborhood')
        }),
        ('Detalles', {
            'fields': ('area_total', 'area_built', 'bedrooms', 'bathrooms', 'parking_spaces', 'floors')
        }),
        ('Precios', {
            'fields': ('price', 'rental_price', 'transaction_type')
        }),
        ('Estado', {
            'fields': ('status', 'is_featured')
        }),
    )

    prepopulated_fields = {'slug': ('title',)}

    def save_model(self, request, obj, form, change):
        if not change:  # Si es un nuevo objeto
            obj.owner = request.user
        super().save_model(request, obj, form, change)


@admin.register(PropertyImage)
class PropertyImageAdmin(admin.ModelAdmin):
    list_display = ['property', 'caption', 'is_main', 'order']
    list_filter = ['is_main', 'property__category']
    search_fields = ['property__title', 'caption']
    list_editable = ['is_main', 'order']


@admin.register(PropertyFeature)
class PropertyFeatureAdmin(admin.ModelAdmin):
    list_display = ['name', 'icon']
    search_fields = ['name']


@admin.register(PropertyInquiry)
class PropertyInquiryAdmin(admin.ModelAdmin):
    list_display = ['property', 'name', 'email', 'phone', 'created_at']
    list_filter = ['created_at', 'property__category']
    search_fields = ['name', 'email', 'phone', 'property__title']
    readonly_fields = ['created_at']