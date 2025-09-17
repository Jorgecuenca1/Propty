// Propty - Custom JavaScript

// WhatsApp Floating Buttons
function toggleWhatsAppButtons() {
    const options = document.getElementById('whatsapp-options');
    options.classList.toggle('show');
}

// Close WhatsApp options when clicking outside
document.addEventListener('click', function(event) {
    const whatsappContainer = document.getElementById('whatsapp-buttons');
    const options = document.getElementById('whatsapp-options');

    if (!whatsappContainer.contains(event.target)) {
        options.classList.remove('show');
    }
});

// Property Inquiry Form
function submitInquiry(propertySlug) {
    const form = document.getElementById('inquiry-form');
    const formData = new FormData(form);

    fetch(`/properties/inquiry/${propertySlug}/`, {
        method: 'POST',
        body: formData,
        headers: {
            'X-CSRFToken': document.querySelector('[name=csrfmiddlewaretoken]').value,
            'X-Requested-With': 'XMLHttpRequest'
        }
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            // Show success message
            showAlert('success', data.message);
            form.reset();
            // Close modal if exists
            const modal = bootstrap.Modal.getInstance(document.getElementById('inquiryModal'));
            if (modal) modal.hide();
        } else {
            showAlert('danger', data.message || 'Error al enviar la consulta');
        }
    })
    .catch(error => {
        console.error('Error:', error);
        showAlert('danger', 'Error al enviar la consulta');
    });
}

// Show Alert Function
function showAlert(type, message) {
    const alertContainer = document.getElementById('alert-container') || createAlertContainer();

    const alert = document.createElement('div');
    alert.className = `alert alert-${type} alert-dismissible fade show`;
    alert.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;

    alertContainer.appendChild(alert);

    // Auto-remove after 5 seconds
    setTimeout(() => {
        if (alert.parentNode) {
            alert.remove();
        }
    }, 5000);
}

function createAlertContainer() {
    const container = document.createElement('div');
    container.id = 'alert-container';
    container.className = 'container mt-3';
    document.querySelector('main').prepend(container);
    return container;
}

// Property Image Gallery
function initializeImageGallery() {
    const galleryImages = document.querySelectorAll('.gallery-image');
    const mainImage = document.getElementById('main-image');

    galleryImages.forEach(img => {
        img.addEventListener('click', function() {
            // Remove active class from all images
            galleryImages.forEach(i => i.classList.remove('active'));
            // Add active class to clicked image
            this.classList.add('active');
            // Update main image
            if (mainImage) {
                mainImage.src = this.src;
            }
        });
    });
}

// Price Formatter
function formatPrice(price) {
    return new Intl.NumberFormat('es-CO', {
        style: 'currency',
        currency: 'COP',
        minimumFractionDigits: 0,
        maximumFractionDigits: 0
    }).format(price);
}

// Search Filters
function initializeSearchFilters() {
    const searchForm = document.getElementById('search-form');
    if (searchForm) {
        const inputs = searchForm.querySelectorAll('input, select');
        inputs.forEach(input => {
            input.addEventListener('change', function() {
                // Auto-submit form when filters change
                if (this.type !== 'text') {
                    searchForm.submit();
                }
            });
        });
    }
}

// Initialize when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    initializeImageGallery();
    initializeSearchFilters();

    // Add smooth scrolling to anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth'
                });
            }
        });
    });
});

// Form validation
function validateForm(formId) {
    const form = document.getElementById(formId);
    const inputs = form.querySelectorAll('input[required], select[required], textarea[required]');
    let isValid = true;

    inputs.forEach(input => {
        if (!input.value.trim()) {
            input.classList.add('is-invalid');
            isValid = false;
        } else {
            input.classList.remove('is-invalid');
        }
    });

    return isValid;
}

// Phone number formatting
function formatPhoneNumber(input) {
    let value = input.value.replace(/\D/g, '');

    if (value.startsWith('57')) {
        value = '+' + value;
    } else if (value.startsWith('3')) {
        value = '+57' + value;
    }

    input.value = value;
}

// Add event listeners for phone inputs
document.addEventListener('DOMContentLoaded', function() {
    const phoneInputs = document.querySelectorAll('input[type="tel"], input[name*="phone"]');
    phoneInputs.forEach(input => {
        input.addEventListener('input', function() {
            formatPhoneNumber(this);
        });
    });
});