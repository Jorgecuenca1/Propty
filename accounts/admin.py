# -*- coding: utf-8 -*-
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, UserProfile


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ['username', 'email', 'first_name', 'last_name', 'user_type', 'is_verified', 'date_joined']
    list_filter = ['user_type', 'is_verified', 'is_staff', 'is_active']
    search_fields = ['username', 'email', 'first_name', 'last_name', 'document_id']

    fieldsets = UserAdmin.fieldsets + (
        ('Informacion Adicional', {
            'fields': ('user_type', 'phone', 'document_id', 'is_verified', 'verification_date')
        }),
    )

    actions = ['verify_users', 'unverify_users']

    def verify_users(self, request, queryset):
        from django.utils import timezone
        updated = queryset.update(is_verified=True, verification_date=timezone.now())
        self.message_user(request, f'{updated} usuarios han sido verificados.')
    verify_users.short_description = "Verificar usuarios seleccionados"

    def unverify_users(self, request, queryset):
        updated = queryset.update(is_verified=False, verification_date=None)
        self.message_user(request, f'{updated} usuarios han sido desverificados.')
    unverify_users.short_description = "Desverificar usuarios seleccionados"


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'get_user_type', 'city', 'company_name', 'created_at']
    list_filter = ['user__user_type', 'city', 'department']
    search_fields = ['user__username', 'user__email', 'company_name', 'city']

    def get_user_type(self, obj):
        return obj.user.get_user_type_display()
    get_user_type.short_description = 'Tipo de Usuario'