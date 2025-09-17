# -*- coding: utf-8 -*-
from django.db import models
from django.conf import settings
from django.urls import reverse
from categories.models import Category


class Property(models.Model):
    PROPERTY_STATUS_CHOICES = [
        ('DISPONIBLE', 'Disponible'),
        ('VENDIDO', 'Vendido'),
        ('RESERVADO', 'Reservado'),
        ('INACTIVO', 'Inactivo'),
    ]

    TRANSACTION_TYPE_CHOICES = [
        ('VENTA', 'Venta'),
        ('ARRIENDO', 'Arriendo'),
        ('VENTA_ARRIENDO', 'Venta o Arriendo'),
    ]

    title = models.CharField(max_length=200, verbose_name="Titulo")
    description = models.TextField(verbose_name="Descripcion")
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="properties")
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="properties")

    # Ubicacion
    address = models.CharField(max_length=300, verbose_name="Direccion")
    city = models.CharField(max_length=100, verbose_name="Ciudad")
    department = models.CharField(max_length=100, verbose_name="Departamento")
    neighborhood = models.CharField(max_length=100, blank=True, verbose_name="Barrio")

    # Detalles de la propiedad
    area_total = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Area Total (m²)")
    area_built = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name="Area Construida (m²)")
    bedrooms = models.PositiveIntegerField(default=0, verbose_name="Habitaciones")
    bathrooms = models.PositiveIntegerField(default=0, verbose_name="Banos")
    parking_spaces = models.PositiveIntegerField(default=0, verbose_name="Parqueaderos")
    floors = models.PositiveIntegerField(default=1, verbose_name="Pisos")

    # Precios
    price = models.DecimalField(max_digits=15, decimal_places=2, verbose_name="Precio")
    rental_price = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True, verbose_name="Precio Arriendo")
    transaction_type = models.CharField(max_length=20, choices=TRANSACTION_TYPE_CHOICES, default='VENTA')

    # Estado y fechas
    status = models.CharField(max_length=20, choices=PROPERTY_STATUS_CHOICES, default='DISPONIBLE')
    is_featured = models.BooleanField(default=False, verbose_name="Destacada")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # SEO
    slug = models.SlugField(unique=True, blank=True)

    class Meta:
        verbose_name = "Propiedad"
        verbose_name_plural = "Propiedades"
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('properties:property_detail', kwargs={'slug': self.slug})

    def get_main_image(self):
        main_image = self.images.filter(is_main=True).first()
        return main_image.image.url if main_image else None


class PropertyImage(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to='properties/', verbose_name="Imagen")
    caption = models.CharField(max_length=200, blank=True, verbose_name="Descripcion")
    is_main = models.BooleanField(default=False, verbose_name="Imagen Principal")
    order = models.PositiveIntegerField(default=0, verbose_name="Orden")

    class Meta:
        verbose_name = "Imagen de Propiedad"
        verbose_name_plural = "Imagenes de Propiedades"
        ordering = ['order']

    def __str__(self):
        return f"Imagen de {self.property.title}"


class PropertyFeature(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Caracteristica")
    icon = models.CharField(max_length=50, blank=True, verbose_name="Icono")

    class Meta:
        verbose_name = "Caracteristica"
        verbose_name_plural = "Caracteristicas"
        ordering = ['name']

    def __str__(self):
        return self.name


class PropertyFeatureAssignment(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name="features")
    feature = models.ForeignKey(PropertyFeature, on_delete=models.CASCADE)
    value = models.CharField(max_length=100, blank=True, verbose_name="Valor")

    class Meta:
        unique_together = ['property', 'feature']
        verbose_name = "Caracteristica de Propiedad"
        verbose_name_plural = "Caracteristicas de Propiedades"

    def __str__(self):
        return f"{self.property.title} - {self.feature.name}"


class PropertyInquiry(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name="inquiries")
    name = models.CharField(max_length=100, verbose_name="Nombre")
    email = models.EmailField(verbose_name="Email")
    phone = models.CharField(max_length=20, verbose_name="Telefono")
    message = models.TextField(verbose_name="Mensaje")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Consulta de Propiedad"
        verbose_name_plural = "Consultas de Propiedades"
        ordering = ['-created_at']

    def __str__(self):
        return f"Consulta de {self.name} para {self.property.title}"