#!/usr/bin/env python
import os
import sys
import django

# Setup Django
sys.path.append(os.path.dirname(__file__))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'propty.settings')
django.setup()

from accounts.models import User, UserProfile
from categories.models import Category
from properties.models import Property, PropertyFeature
from django.utils.text import slugify

def create_sample_data():
    print("Creando datos de ejemplo...")

    # Crear categorías
    categories_data = [
        {'name': 'Casas', 'description': 'Casas unifamiliares y residencias', 'icon': 'home'},
        {'name': 'Apartamentos', 'description': 'Apartamentos y condominios', 'icon': 'building'},
        {'name': 'Lotes', 'description': 'Terrenos y lotes para construcción', 'icon': 'map'},
        {'name': 'Casa Quintas', 'description': 'Casas campestres y quintas', 'icon': 'tree'},
        {'name': 'Cabañas', 'description': 'Cabañas y casas de campo', 'icon': 'mountain'},
        {'name': 'Oficinas', 'description': 'Espacios comerciales y oficinas', 'icon': 'briefcase'},
        {'name': 'Locales', 'description': 'Locales comerciales', 'icon': 'store'},
    ]

    for cat_data in categories_data:
        category, created = Category.objects.get_or_create(
            name=cat_data['name'],
            defaults={
                'description': cat_data['description'],
                'slug': slugify(cat_data['name']),
                'icon': cat_data['icon'],
                'active': True
            }
        )
        if created:
            print(f"Categoría creada: {category.name}")

    # Crear usuario de ejemplo
    user, created = User.objects.get_or_create(
        username='propietario1',
        defaults={
            'email': 'propietario1@propty.com',
            'first_name': 'Juan',
            'last_name': 'Pérez',
            'user_type': 'NATURAL',
            'phone': '+573001234567',
            'is_verified': True
        }
    )
    if created:
        user.set_password('demo123')
        user.save()
        # Crear perfil
        UserProfile.objects.create(
            user=user,
            city='Bogotá',
            department='Cundinamarca',
            address='Carrera 10 #20-30',
            bio='Propietario con más de 10 años de experiencia en bienes raíces.'
        )
        print(f"Usuario creado: {user.username}")

    # Crear propiedades de ejemplo
    casa_category = Category.objects.get(name='Casas')
    apto_category = Category.objects.get(name='Apartamentos')
    lote_category = Category.objects.get(name='Lotes')

    properties_data = [
        {
            'title': 'Casa Moderna en Chapinero',
            'description': 'Hermosa casa moderna de 3 pisos en el corazón de Chapinero. Completamente renovada con acabados de lujo, cocina integral, jardín privado y excelente ubicación cerca al transporte público.',
            'category': casa_category,
            'address': 'Carrera 13 #63-45',
            'city': 'Bogotá',
            'department': 'Cundinamarca',
            'neighborhood': 'Chapinero',
            'area_total': 180.00,
            'area_built': 160.00,
            'bedrooms': 4,
            'bathrooms': 3,
            'parking_spaces': 2,
            'floors': 3,
            'price': 650000000,
            'transaction_type': 'VENTA',
            'is_featured': True,
            'status': 'DISPONIBLE'
        },
        {
            'title': 'Apartamento Ejecutivo Zona Rosa',
            'description': 'Elegante apartamento en el exclusivo sector de la Zona Rosa. Cuenta con 2 habitaciones, sala con balcón, cocina americana y una ubicación privilegiada cerca a los mejores restaurantes y centros comerciales.',
            'category': apto_category,
            'address': 'Carrera 14 #82-33',
            'city': 'Bogotá',
            'department': 'Cundinamarca',
            'neighborhood': 'Zona Rosa',
            'area_total': 85.00,
            'area_built': 85.00,
            'bedrooms': 2,
            'bathrooms': 2,
            'parking_spaces': 1,
            'floors': 1,
            'price': 420000000,
            'transaction_type': 'VENTA',
            'is_featured': True,
            'status': 'DISPONIBLE'
        },
        {
            'title': 'Lote en Chía - Excelente Inversión',
            'description': 'Terreno plano de 500m² en Chía, perfecto para construcción de vivienda familiar. Cuenta con todos los servicios públicos disponibles y excelente vía de acceso.',
            'category': lote_category,
            'address': 'Vereda San Gabriel',
            'city': 'Chía',
            'department': 'Cundinamarca',
            'area_total': 500.00,
            'bedrooms': 0,
            'bathrooms': 0,
            'parking_spaces': 0,
            'floors': 1,
            'price': 280000000,
            'transaction_type': 'VENTA',
            'is_featured': False,
            'status': 'DISPONIBLE'
        },
        {
            'title': 'Casa Quinta en La Calera',
            'description': 'Hermosa casa quinta con amplio jardín, piscina y zona BBQ. Perfecta para familias que buscan tranquilidad y aire puro, a solo 30 minutos de Bogotá.',
            'category': Category.objects.get(name='Casa Quintas'),
            'address': 'Km 12 Vía La Calera',
            'city': 'La Calera',
            'department': 'Cundinamarca',
            'area_total': 2000.00,
            'area_built': 220.00,
            'bedrooms': 5,
            'bathrooms': 4,
            'parking_spaces': 4,
            'floors': 2,
            'price': 850000000,
            'transaction_type': 'VENTA_ARRIENDO',
            'rental_price': 4500000,
            'is_featured': True,
            'status': 'DISPONIBLE'
        },
        {
            'title': 'Apartamento en Arriendo - Chapinero',
            'description': 'Cómodo apartamento de 1 habitación en edificio moderno con portería 24 horas, gimnasio y salón social. Ideal para profesionales jóvenes.',
            'category': apto_category,
            'address': 'Calle 57 #11-45',
            'city': 'Bogotá',
            'department': 'Cundinamarca',
            'neighborhood': 'Chapinero',
            'area_total': 45.00,
            'area_built': 45.00,
            'bedrooms': 1,
            'bathrooms': 1,
            'parking_spaces': 1,
            'floors': 1,
            'price': 320000000,
            'rental_price': 1800000,
            'transaction_type': 'ARRIENDO',
            'is_featured': False,
            'status': 'DISPONIBLE'
        },
    ]

    for prop_data in properties_data:
        property_obj, created = Property.objects.get_or_create(
            title=prop_data['title'],
            defaults={
                'description': prop_data['description'],
                'category': prop_data['category'],
                'owner': user,
                'address': prop_data['address'],
                'city': prop_data['city'],
                'department': prop_data['department'],
                'neighborhood': prop_data.get('neighborhood', ''),
                'area_total': prop_data['area_total'],
                'area_built': prop_data.get('area_built'),
                'bedrooms': prop_data['bedrooms'],
                'bathrooms': prop_data['bathrooms'],
                'parking_spaces': prop_data['parking_spaces'],
                'floors': prop_data['floors'],
                'price': prop_data['price'],
                'rental_price': prop_data.get('rental_price'),
                'transaction_type': prop_data['transaction_type'],
                'is_featured': prop_data['is_featured'],
                'status': prop_data['status'],
                'slug': slugify(prop_data['title'])
            }
        )
        if created:
            print(f"Propiedad creada: {property_obj.title}")

    # Crear características comunes
    features_data = [
        {'name': 'Piscina', 'icon': 'swimming-pool'},
        {'name': 'Jardín', 'icon': 'seedling'},
        {'name': 'Terraza', 'icon': 'building'},
        {'name': 'Balcón', 'icon': 'building'},
        {'name': 'Walk-in Closet', 'icon': 'tshirt'},
        {'name': 'Chimenea', 'icon': 'fire'},
        {'name': 'Estudio', 'icon': 'book'},
        {'name': 'Cuarto de Servicio', 'icon': 'broom'},
        {'name': 'Zona de Lavandería', 'icon': 'tshirt'},
        {'name': 'Portería 24h', 'icon': 'shield-alt'},
    ]

    for feat_data in features_data:
        feature, created = PropertyFeature.objects.get_or_create(
            name=feat_data['name'],
            defaults={'icon': feat_data['icon']}
        )
        if created:
            print(f"Característica creada: {feature.name}")

    print("\n✅ Datos de ejemplo creados exitosamente!")
    print("\n📊 Resumen:")
    print(f"- Categorías: {Category.objects.count()}")
    print(f"- Propiedades: {Property.objects.count()}")
    print(f"- Usuarios: {User.objects.count()}")
    print(f"- Características: {PropertyFeature.objects.count()}")

if __name__ == '__main__':
    create_sample_data()