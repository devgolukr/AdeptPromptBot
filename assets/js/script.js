// TaskMaster JavaScript
document.addEventListener('DOMContentLoaded', function() {
    // Modal functionality
    const modal = document.getElementById('taskModal');
    const addTaskBtn = document.getElementById('addTaskBtn');
    const emptyStateBtn = document.getElementById('emptyStateBtn');
    const closeBtn = document.querySelector('.close');
    
    // Open modal
    function openModal() {
        if (modal) {
            modal.style.display = 'block';
            document.body.style.overflow = 'hidden';
        }
    }
    
    // Close modal
    function closeModal() {
        if (modal) {
            modal.style.display = 'none';
            document.body.style.overflow = 'auto';
            // Reset form
            const form = modal.querySelector('form');
            if (form) {
                form.reset();
            }
        }
    }
    
    // Event listeners for modal
    if (addTaskBtn) {
        addTaskBtn.addEventListener('click', openModal);
    }
    
    if (emptyStateBtn) {
        emptyStateBtn.addEventListener('click', openModal);
    }
    
    if (closeBtn) {
        closeBtn.addEventListener('click', closeModal);
    }
    
    // Close modal when clicking outside
    window.addEventListener('click', function(event) {
        if (event.target === modal) {
            closeModal();
        }
    });
    
    // Close modal with Escape key
    document.addEventListener('keydown', function(event) {
        if (event.key === 'Escape' && modal && modal.style.display === 'block') {
            closeModal();
        }
    });
    
    // Auto-hide alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(function(alert) {
        setTimeout(function() {
            alert.style.opacity = '0';
            alert.style.transform = 'translateY(-20px)';
            setTimeout(function() {
                alert.remove();
            }, 300);
        }, 5000);
    });
    
    // Dropdown functionality
    const dropdownBtns = document.querySelectorAll('.dropdown-btn');
    dropdownBtns.forEach(function(btn) {
        btn.addEventListener('click', function(e) {
            e.stopPropagation();
            const dropdown = btn.closest('.dropdown');
            const content = dropdown.querySelector('.dropdown-content');
            
            // Close other dropdowns
            document.querySelectorAll('.dropdown-content').forEach(function(otherContent) {
                if (otherContent !== content) {
                    otherContent.style.opacity = '0';
                    otherContent.style.visibility = 'hidden';
                    otherContent.style.transform = 'translateY(-10px)';
                }
            });
            
            // Toggle current dropdown
            if (content.style.opacity === '1') {
                content.style.opacity = '0';
                content.style.visibility = 'hidden';
                content.style.transform = 'translateY(-10px)';
            } else {
                content.style.opacity = '1';
                content.style.visibility = 'visible';
                content.style.transform = 'translateY(0)';
            }
        });
    });
    
    // Close dropdowns when clicking outside
    document.addEventListener('click', function() {
        document.querySelectorAll('.dropdown-content').forEach(function(content) {
            content.style.opacity = '0';
            content.style.visibility = 'hidden';
            content.style.transform = 'translateY(-10px)';
        });
    });
    
    // Form validation
    const forms = document.querySelectorAll('form');
    forms.forEach(function(form) {
        form.addEventListener('submit', function(e) {
            const requiredFields = form.querySelectorAll('[required]');
            let isValid = true;
            
            requiredFields.forEach(function(field) {
                if (!field.value.trim()) {
                    isValid = false;
                    field.style.borderColor = '#dc3545';
                    field.focus();
                    
                    // Reset border color on input
                    field.addEventListener('input', function() {
                        field.style.borderColor = '#e9ecef';
                    });
                } else {
                    field.style.borderColor = '#e9ecef';
                }
            });
            
            if (!isValid) {
                e.preventDefault();
                showNotification('Please fill in all required fields.', 'error');
            }
        });
    });
    
    // Password confirmation validation
    const confirmPasswordField = document.getElementById('confirm_password');
    const passwordField = document.getElementById('password');
    
    if (confirmPasswordField && passwordField) {
        function validatePasswords() {
            if (passwordField.value !== confirmPasswordField.value) {
                confirmPasswordField.setCustomValidity('Passwords do not match');
                confirmPasswordField.style.borderColor = '#dc3545';
            } else {
                confirmPasswordField.setCustomValidity('');
                confirmPasswordField.style.borderColor = '#e9ecef';
            }
        }
        
        passwordField.addEventListener('input', validatePasswords);
        confirmPasswordField.addEventListener('input', validatePasswords);
    }
    
    // Set minimum date for due date field
    const dueDateField = document.getElementById('due_date');
    if (dueDateField) {
        const today = new Date().toISOString().split('T')[0];
        dueDateField.setAttribute('min', today);
    }
    
    // Progress bar animation
    const progressFills = document.querySelectorAll('.progress-fill');
    progressFills.forEach(function(fill) {
        const width = fill.style.width;
        fill.style.width = '0%';
        setTimeout(function() {
            fill.style.width = width;
        }, 500);
    });
    
    // Smooth scrolling for anchor links
    const anchorLinks = document.querySelectorAll('a[href^="#"]');
    anchorLinks.forEach(function(link) {
        link.addEventListener('click', function(e) {
            const targetId = link.getAttribute('href').substring(1);
            const targetElement = document.getElementById(targetId);
            
            if (targetElement) {
                e.preventDefault();
                targetElement.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
    
    // Animation on scroll
    function animateOnScroll() {
        const elements = document.querySelectorAll('.feature-card, .stat-card, .task-card');
        
        elements.forEach(function(element) {
            const elementTop = element.getBoundingClientRect().top;
            const elementVisible = 150;
            
            if (elementTop < window.innerHeight - elementVisible) {
                element.style.opacity = '1';
                element.style.transform = 'translateY(0)';
            }
        });
    }
    
    // Initialize elements for animation
    const animatedElements = document.querySelectorAll('.feature-card, .stat-card, .task-card');
    animatedElements.forEach(function(element) {
        element.style.opacity = '0';
        element.style.transform = 'translateY(20px)';
        element.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
    });
    
    // Run animation on scroll
    window.addEventListener('scroll', animateOnScroll);
    animateOnScroll(); // Run once on load
    
    // Mobile menu functionality (if needed in future)
    const mobileMenuBtn = document.querySelector('.mobile-menu-btn');
    const navMenu = document.querySelector('.nav-menu');
    
    if (mobileMenuBtn && navMenu) {
        mobileMenuBtn.addEventListener('click', function() {
            navMenu.classList.toggle('mobile-active');
        });
    }
    
    // Search functionality (if needed in future)
    const searchInput = document.getElementById('searchInput');
    if (searchInput) {
        searchInput.addEventListener('input', function() {
            const searchTerm = searchInput.value.toLowerCase();
            const taskCards = document.querySelectorAll('.task-card');
            
            taskCards.forEach(function(card) {
                const title = card.querySelector('h4').textContent.toLowerCase();
                const description = card.querySelector('.task-description p');
                const descText = description ? description.textContent.toLowerCase() : '';
                
                if (title.includes(searchTerm) || descText.includes(searchTerm)) {
                    card.style.display = 'block';
                } else {
                    card.style.display = 'none';
                }
            });
        });
    }
    
    // Notification system
    function showNotification(message, type = 'info') {
        const notification = document.createElement('div');
        notification.className = `alert alert-${type}`;
        notification.innerHTML = `
            <i class="fas fa-${type === 'error' ? 'exclamation-circle' : 'info-circle'}"></i>
            ${message}
        `;
        
        // Insert at top of main content
        const mainContent = document.querySelector('.main-content');
        if (mainContent) {
            mainContent.insertBefore(notification, mainContent.firstChild);
            
            // Auto-hide after 5 seconds
            setTimeout(function() {
                notification.style.opacity = '0';
                notification.style.transform = 'translateY(-20px)';
                setTimeout(function() {
                    notification.remove();
                }, 300);
            }, 5000);
        }
    }
    
    // Make functions globally available
    window.closeModal = closeModal;
    window.showNotification = showNotification;
});

// Utility functions
function confirmDelete() {
    return confirm('Are you sure you want to delete this task? This action cannot be undone.');
}

// Performance optimization - lazy loading for images (if any)
document.addEventListener('DOMContentLoaded', function() {
    const images = document.querySelectorAll('img[data-src]');
    
    if ('IntersectionObserver' in window) {
        const imageObserver = new IntersectionObserver(function(entries, observer) {
            entries.forEach(function(entry) {
                if (entry.isIntersecting) {
                    const img = entry.target;
                    img.src = img.dataset.src;
                    img.classList.remove('lazy');
                    imageObserver.unobserve(img);
                }
            });
        });
        
        images.forEach(function(img) {
            imageObserver.observe(img);
        });
    } else {
        // Fallback for browsers without IntersectionObserver
        images.forEach(function(img) {
            img.src = img.dataset.src;
        });
    }
});