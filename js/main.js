// Atomy.pk - Main JavaScript

document.addEventListener('DOMContentLoaded', function() {
    // Initialize all components
    initHeroSlider();
    initStickyHeader();
    initMobileMenu();
    initCart();
});

// Hero Slider
let currentSlide = 0;
const slides = document.querySelectorAll('.hero-slide');
const dots = document.querySelectorAll('.slider-dot');

function initHeroSlider() {
    if (slides.length === 0) return;
    
    // Auto-advance slides every 5 seconds
    setInterval(() => {
        currentSlide = (currentSlide + 1) % slides.length;
        showSlide(currentSlide);
    }, 5000);
    
    // Add click handlers to dots
    dots.forEach((dot, index) => {
        dot.addEventListener('click', () => {
            currentSlide = index;
            showSlide(currentSlide);
        });
    });
}

function showSlide(index) {
    slides.forEach((slide, i) => {
        slide.classList.toggle('active', i === index);
    });
    
    dots.forEach((dot, i) => {
        dot.classList.toggle('active', i === index);
    });
}

// Sticky Header
function initStickyHeader() {
    const header = document.querySelector('.header');
    if (!header) return;
    
    let lastScroll = 0;
    
    window.addEventListener('scroll', () => {
        const currentScroll = window.pageYOffset;
        
        if (currentScroll > 100) {
            header.style.boxShadow = '0 2px 20px rgba(0, 0, 0, 0.15)';
        } else {
            header.style.boxShadow = '0 2px 10px rgba(0, 0, 0, 0.1)';
        }
        
        lastScroll = currentScroll;
    });
}

// Mobile Menu Toggle
function initMobileMenu() {
    const navMenu = document.querySelector('.nav-menu');
    if (!navMenu) return;
    
    // Create mobile menu toggle button if needed
    const toggleBtn = document.createElement('button');
    toggleBtn.className = 'mobile-menu-toggle';
    toggleBtn.innerHTML = '<i class="fas fa-bars"></i>';
    toggleBtn.style.cssText = `
        display: none;
        background: none;
        border: none;
        font-size: 24px;
        cursor: pointer;
        color: var(--text-primary);
    `;
    
    // Show on mobile
    const checkMobile = () => {
        if (window.innerWidth <= 992) {
            toggleBtn.style.display = 'block';
        } else {
            toggleBtn.style.display = 'none';
            navMenu.style.display = 'flex';
        }
    };
    
    checkMobile();
    window.addEventListener('resize', checkMobile);
    
    toggleBtn.addEventListener('click', () => {
        navMenu.style.display = navMenu.style.display === 'flex' ? 'none' : 'flex';
        navMenu.style.flexDirection = 'column';
        navMenu.style.position = 'absolute';
        navMenu.style.top = '80px';
        navMenu.style.left = '0';
        navMenu.style.right = '0';
        navMenu.style.background = 'white';
        navMenu.style.padding = '20px';
        navMenu.style.boxShadow = '0 5px 15px rgba(0,0,0,0.1)';
    });
    
    document.querySelector('.header-main').appendChild(toggleBtn);
}

// Shopping Cart Functionality
let cart = [];

function initCart() {
    updateCartCount();
    loadCartFromStorage();
}

function addToCart(productName, price = 0) {
    const existingItem = cart.find(item => item.name === productName);
    
    if (existingItem) {
        existingItem.quantity += 1;
    } else {
        cart.push({
            name: productName,
            price: price,
            quantity: 1
        });
    }
    
    saveCartToStorage();
    updateCartCount();
    
    // Show notification
    showNotification(`${productName} added to cart!`);
}

function removeFromCart(productName) {
    cart = cart.filter(item => item.name !== productName);
    saveCartToStorage();
    updateCartCount();
}

function updateCartCount() {
    const badge = document.querySelector('.icon-btn .badge');
    if (badge) {
        const totalItems = cart.reduce((sum, item) => sum + item.quantity, 0);
        badge.textContent = totalItems;
    }
}

function saveCartToStorage() {
    localStorage.setItem('atomy_cart', JSON.stringify(cart));
}

function loadCartFromStorage() {
    const savedCart = localStorage.getItem('atomy_cart');
    if (savedCart) {
        cart = JSON.parse(savedCart);
        updateCartCount();
    }
}

// Notification System
function showNotification(message, type = 'success') {
    const notification = document.createElement('div');
    notification.className = 'notification';
    notification.style.cssText = `
        position: fixed;
        bottom: 30px;
        right: 30px;
        background-color: ${type === 'success' ? 'var(--success-color)' : 'var(--error-color)'};
        color: white;
        padding: 15px 25px;
        border-radius: 4px;
        box-shadow: 0 5px 15px rgba(0,0,0,0.2);
        z-index: 9999;
        animation: slideIn 0.3s ease;
    `;
    notification.textContent = message;
    
    document.body.appendChild(notification);
    
    setTimeout(() => {
        notification.style.animation = 'slideOut 0.3s ease';
        setTimeout(() => notification.remove(), 300);
    }, 3000);
}

// Add CSS animations for notifications
const style = document.createElement('style');
style.textContent = `
    @keyframes slideIn {
        from {
            transform: translateX(100%);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    
    @keyframes slideOut {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(100%);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);

// Smooth Scroll for Anchor Links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        e.preventDefault();
        const targetId = this.getAttribute('href');
        if (targetId === '#') return;
        
        const targetElement = document.querySelector(targetId);
        if (targetElement) {
            const headerOffset = 80;
            const elementPosition = targetElement.getBoundingClientRect().top;
            const offsetPosition = elementPosition + window.pageYOffset - headerOffset;
            
            window.scrollTo({
                top: offsetPosition,
                behavior: 'smooth'
            });
        }
    });
});

// Form Validation Helper
function validateForm(form) {
    const inputs = form.querySelectorAll('input[required]');
    let isValid = true;
    
    inputs.forEach(input => {
        if (!input.value.trim()) {
            input.style.borderColor = 'var(--error-color)';
            isValid = false;
        } else {
            input.style.borderColor = '';
        }
    });
    
    return isValid;
}

// Search Functionality
function performSearch(query) {
    if (!query.trim()) return;
    window.location.href = `/search?q=${encodeURIComponent(query)}`;
}

// Product Quick View
function quickView(productId) {
    // This would open a modal with product details
    console.log('Quick view for product:', productId);
}

// Wishlist Functionality
function toggleWishlist(productId) {
    const wishlist = JSON.parse(localStorage.getItem('atomy_wishlist') || '[]');
    const index = wishlist.indexOf(productId);
    
    if (index > -1) {
        wishlist.splice(index, 1);
        showNotification('Removed from wishlist');
    } else {
        wishlist.push(productId);
        showNotification('Added to wishlist');
    }
    
    localStorage.setItem('atomy_wishlist', JSON.stringify(wishlist));
}

// Lazy Loading Images
if ('IntersectionObserver' in window) {
    const imageObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const img = entry.target;
                if (img.dataset.src) {
                    img.src = img.dataset.src;
                    img.removeAttribute('data-src');
                }
                observer.unobserve(img);
            }
        });
    });
    
    document.querySelectorAll('img[data-src]').forEach(img => {
        imageObserver.observe(img);
    });
}

// Tab Switching Function
function switchTab(tabGroup, tabId) {
    const tabs = document.querySelectorAll(`[data-tab-group="${tabGroup}"]`);
    const contents = document.querySelectorAll(`[data-tab-content="${tabGroup}"]`);
    
    tabs.forEach(tab => {
        tab.classList.toggle('active', tab.dataset.tabId === tabId);
    });
    
    contents.forEach(content => {
        content.classList.toggle('active', content.dataset.tabId === tabId);
    });
}

// Accordion Functionality
function toggleAccordion(header) {
    const content = header.nextElementSibling;
    const isActive = content.style.maxHeight;
    
    // Close all accordions
    document.querySelectorAll('.accordion-content').forEach(acc => {
        acc.style.maxHeight = null;
    });
    
    // Open clicked accordion if it wasn't active
    if (!isActive) {
        content.style.maxHeight = content.scrollHeight + 'px';
    }
}

// Countdown Timer
function startCountdown(elementId, endDate) {
    const element = document.getElementById(elementId);
    if (!element) return;
    
    const interval = setInterval(() => {
        const now = new Date().getTime();
        const distance = endDate - now;
        
        if (distance < 0) {
            clearInterval(interval);
            element.innerHTML = 'EXPIRED';
            return;
        }
        
        const days = Math.floor(distance / (1000 * 60 * 60 * 24));
        const hours = Math.floor((distance % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
        const minutes = Math.floor((distance % (1000 * 60 * 60)) / (1000 * 60));
        const seconds = Math.floor((distance % (1000 * 60)) / 1000);
        
        element.innerHTML = `${days}d ${hours}h ${minutes}m ${seconds}s`;
    }, 1000);
}

// Export functions for global use
window.addToCart = addToCart;
window.removeFromCart = removeFromCart;
window.performSearch = performSearch;
window.quickView = quickView;
window.toggleWishlist = toggleWishlist;
window.switchTab = switchTab;
window.toggleAccordion = toggleAccordion;
window.startCountdown = startCountdown;

console.log('Atomy.pk initialized successfully!');
