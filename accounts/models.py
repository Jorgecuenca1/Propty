from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    USER_TYPE_CHOICES = [
        ('NATURAL', 'Persona Natural'),
        ('JURIDICA', 'Persona Jurídica'),
        ('ADMIN', 'Administrador'),
    ]

    user_type = models.CharField(max_length=10, choices=USER_TYPE_CHOICES, default='NATURAL')
    phone = models.CharField(max_length=20, blank=True, verbose_name="Teléfono")
    document_id = models.CharField(max_length=20, unique=True, null=True, blank=True, verbose_name="Documento")
    is_verified = models.BooleanField(default=False, verbose_name="Usuario Verificado")
    verification_date = models.DateTimeField(null=True, blank=True, verbose_name="Fecha de Verificación")

    class Meta:
        verbose_name = "Usuario"
        verbose_name_plural = "Usuarios"

    def __str__(self):
        return f"{self.get_full_name() or self.username} ({self.get_user_type_display()})"


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')

    # Campos para persona natural
    birthdate = models.DateField(null=True, blank=True, verbose_name="Fecha de Nacimiento")

    # Campos para persona jurídica
    company_name = models.CharField(max_length=200, blank=True, verbose_name="Razón Social")
    tax_id = models.CharField(max_length=50, blank=True, verbose_name="NIT/RUT")
    legal_representative = models.CharField(max_length=200, blank=True, verbose_name="Representante Legal")

    # Campos comunes
    address = models.TextField(blank=True, verbose_name="Dirección")
    city = models.CharField(max_length=100, blank=True, verbose_name="Ciudad")
    department = models.CharField(max_length=100, blank=True, verbose_name="Departamento")
    bio = models.TextField(blank=True, verbose_name="Descripción/Bio")
    profile_image = models.ImageField(upload_to='profiles/', blank=True, null=True, verbose_name="Foto de Perfil")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Perfil de Usuario"
        verbose_name_plural = "Perfiles de Usuario"

    def __str__(self):
        return f"Perfil de {self.user.username}"
