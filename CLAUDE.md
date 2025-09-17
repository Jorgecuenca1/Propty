# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This repository contains a Django-based medical appointments management system (`citas_medicas/`) designed for healthcare facilities. The system manages patient appointments, doctor availability, and clinic operations with role-based access control.

## Key Commands

### Development Environment
```bash
# Navigate to main project
cd ../citas_medicas

# Activate virtual environment
source .venv/bin/activate  # Linux/Mac
# or
.venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt

# Run development server
python manage.py runserver

# Create and apply migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Collect static files
python manage.py collectstatic

# Run management command to rebuild availability slots
python manage.py rebuild_slots
```

### Testing and Quality
```bash
# Run tests (if using pytest)
pytest

# Code formatting and linting
black .
flake8
isort .
pylint **/*.py
```

## Architecture Overview

### Core Domain Models

**User Management (`accounts/`)**
- Custom User model with role-based access (ADMIN, RECEP, MEDICO, PACIENTE, SOPORTE)
- Role-based dashboards and permissions

**Core Data (`core/`)**
- `Specialty`: Medical specialties (Cardiology, Dermatology, etc.)
- `Location`: Clinic locations/branches
- `Room`: Physical consultation rooms with resource tags

**Medical Entities**
- `Doctor` (`doctors/`): Extends User, linked to specialties and locations
- `Patient` (`patients/`): Extends User, contains medical info

**Appointment System**
- `AppointmentType` (`appointments/`): Defines appointment categories with duration and resource requirements
- `Appointment`: Links patients to time slots with comprehensive status tracking

**Availability Management (`availability/`)**
- `ScheduleTemplate`: Weekly recurring doctor schedules
- `Slot`: Individual available time slots (generated from templates)
- `TimeOff`: Doctor unavailability periods
- `Holiday`: Location-specific holidays

### Key Relationships

```
User (with roles) → Doctor/Patient profiles
Doctor → ScheduleTemplate → Slots
Slot + Patient → Appointment
Location → Rooms, Doctors, Holidays
Specialty → Doctors, ScheduleTemplates
```

### Data Flow

1. **Schedule Setup**: Doctors have ScheduleTemplates defining weekly availability
2. **Slot Generation**: Management command creates individual Slots from templates
3. **Booking**: Patients book appointments by claiming available Slots
4. **Status Tracking**: Appointments progress through status workflow (RESERVADO → CONFIRMADO → ATENDIDO)

## Important Files

- `medical_appointments/settings.py`: Main Django settings, includes AI assistant and extensive CORS configuration
- `medical_appointments/urls.py`: URL routing with role-based dashboard
- `availability/management/commands/rebuild_slots.py`: Slot generation logic
- `create_seed_data.py`: Database seeding script
- Templates in `templates/` organized by app with role-specific dashboards

## Development Notes

### Database
- Uses SQLite by default (`db.sqlite3`)
- Custom AUTH_USER_MODEL = 'accounts.User'
- Colombian locale (`es-co`) and timezone (`America/Bogota`)

### Key Features
- Multi-location clinic support
- Resource-based room allocation
- Overbooking capabilities
- Appointment rescheduling with audit trail
- AI assistant integration (`ai_assistant/` app)
- Comprehensive appointment status workflow

### Role-Based Access
- **ADMIN**: Full system access
- **RECEP**: Reception desk operations
- **MEDICO**: Doctor portal and schedule management
- **PACIENTE**: Patient portal and appointment booking
- **SOPORTE**: Support and business intelligence

### Time Management
- All scheduling based on Colombian timezone
- Buffer times supported (before/after appointments)
- Holiday and time-off management
- Slot-based availability system

## AI Assistant Integration

The system includes an AI assistant module (`ai_assistant/`) for intelligent appointment management and patient interaction support.