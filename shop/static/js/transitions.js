class SmoothTransitions {
    constructor() {
        this.init();
    }

    init() {
        this.mainContent = document.getElementById('mainContent');
        this.loadingOverlay = document.getElementById('loadingOverlay');

        this.setupEventListeners();
        this.animatePageLoad();
        this.setupScrollAnimations();
    }

    animatePageLoad() {
        if (this.mainContent) {
            setTimeout(() => {
                this.mainContent.classList.add('page-loaded');
            }, 100);
        }

        if (this.loadingOverlay) {
            setTimeout(() => {
                this.loadingOverlay.style.opacity = '0';
                setTimeout(() => {
                    this.loadingOverlay.style.display = 'none';
                }, 500);
            }, 100);
        }
    }


    setupEventListeners() {

        document.addEventListener('click', (e) => {
            this.handleLinkClick(e);
        });

        document.addEventListener('click', (e) => {
            this.handleAnchorClick(e);
        });

        this.setupMutationObserver();
    }

    handleLinkClick(e) {
        const link = e.target.closest('a[data-link]');
        if (link && link.href && !link.target) {
            e.preventDefault();
            this.navigateToPage(link.href);
        }
    }

    navigateToPage(url) {

        if (this.mainContent) {
            this.mainContent.classList.remove('page-loaded');
        }

        if (this.loadingOverlay) {
            this.loadingOverlay.style.display = 'flex';
            this.loadingOverlay.style.opacity = '1';
        }

        setTimeout(() => {
            window.location.href = url;
        }, 500);
    }

    handleAnchorClick(e) {
        if (e.target.hash && e.target.href.includes(window.location.pathname)) {
            e.preventDefault();
            const target = document.querySelector(e.target.hash);
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        }
    }

    setupScrollAnimations() {
        const animateOnScroll = () => {
            const elements = document.querySelectorAll('.fade-in-up, .product-card, .card');
            elements.forEach(element => {
                const elementTop = element.getBoundingClientRect().top;
                const windowHeight = window.innerHeight;

                if (elementTop < windowHeight - 100) {
                    element.classList.add('visible');
                }
            });
        };

        const elements = document.querySelectorAll('.fade-in-up, .product-card, .card');
        elements.forEach(element => {
            if (!element.classList.contains('product-card') && !element.classList.contains('card')) {
                element.classList.add('fade-in-up');
            }
        });

        window.addEventListener('scroll', animateOnScroll);
        animateOnScroll();
    }

    animateCounter(element, newValue) {
        const oldValue = parseInt(element.textContent) || 0;
        const duration = 500;
        const startTime = performance.now();

        const updateCounter = (currentTime) => {
            const elapsed = currentTime - startTime;
            const progress = Math.min(elapsed / duration, 1);

            const easeOut = 1 - Math.pow(1 - progress, 3);
            const currentValue = Math.round(oldValue + (newValue - oldValue) * easeOut);

            element.textContent = currentValue;

            if (progress < 1) {
                requestAnimationFrame(updateCounter);
            } else {

                element.classList.add('pulse');
                setTimeout(() => {
                    element.classList.remove('pulse');
                }, 500);
            }
        };

        requestAnimationFrame(updateCounter);
    }

    setupMutationObserver() {
        const observer = new MutationObserver((mutations) => {
            mutations.forEach((mutation) => {
                if (mutation.type === 'childList') {
                    mutation.addedNodes.forEach((node) => {
                        if (node.nodeType === 1) {
                            const counters = node.querySelectorAll('.cart-badge');
                            counters.forEach(counter => {
                                const newValue = parseInt(counter.textContent);
                                if (!isNaN(newValue)) {
                                    this.animateCounter(counter, newValue);
                                }
                            });
                        }
                    });
                }
            });
        });

        observer.observe(document.body, {
            childList: true,
            subtree: true
        });
    }

    refreshAnimations() {
        this.setupScrollAnimations();
    }
}

document.addEventListener('DOMContentLoaded', function() {
    window.smoothTransitions = new SmoothTransitions();
});


const AnimationUtils = {

    fadeIn: (element, duration = 500) => {
        element.style.opacity = '0';
        element.style.display = 'block';

        let start = null;
        const animate = (timestamp) => {
            if (!start) start = timestamp;
            const progress = timestamp - start;
            const opacity = Math.min(progress / duration, 1);

            element.style.opacity = opacity;

            if (progress < duration) {
                requestAnimationFrame(animate);
            }
        };

        requestAnimationFrame(animate);
    },

    fadeOut: (element, duration = 500) => {
        let start = null;
        const animate = (timestamp) => {
            if (!start) start = timestamp;
            const progress = timestamp - start;
            const opacity = 1 - Math.min(progress / duration, 1);

            element.style.opacity = opacity;

            if (progress < duration) {
                requestAnimationFrame(animate);
            } else {
                element.style.display = 'none';
            }
        };

        requestAnimationFrame(animate);
    },

    shake: (element) => {
        element.style.animation = 'none';
        setTimeout(() => {
            element.style.animation = 'shake 0.5s ease-in-out';
        }, 10);
    }
};

const shakeStyle = document.createElement('style');
shakeStyle.textContent = `
    @keyframes shake {
        0%, 100% { transform: translateX(0); }
        25% { transform: translateX(-5px); }
        75% { transform: translateX(5px); }
    }
`;
document.head.appendChild(shakeStyle);
// Плавная прокрутка наверх
class ScrollToTop {
    constructor() {
        this.button = null;
        this.init();
    }

    init() {
        this.createButton();
        this.setupEventListeners();
    }

    createButton() {
        this.button = document.createElement('button');
        this.button.id = 'scrollToTop';
        this.button.className = 'scroll-to-top';
        this.button.innerHTML = '↑';
        this.button.setAttribute('aria-label', 'Наверх');
        this.button.style.cssText = `
            position: fixed;
            bottom: 30px;
            right: 30px;
            width: 50px;
            height: 50px;
            border: none;
            border-radius: 50%;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            font-size: 20px;
            cursor: pointer;
            opacity: 0;
            visibility: hidden;
            transition: all 0.3s ease;
            box-shadow: 0 4px 15px rgba(0,0,0,0.2);
            z-index: 1000;
        `;
        document.body.appendChild(this.button);
    }

    setupEventListeners() {
        window.addEventListener('scroll', () => this.toggleButton());
        this.button.addEventListener('click', () => this.scrollToTop());

        // Стиль при наведении
        this.button.addEventListener('mouseenter', () => {
            this.button.style.transform = 'translateY(-3px)';
            this.button.style.boxShadow = '0 6px 20px rgba(0,0,0,0.3)';
        });

        this.button.addEventListener('mouseleave', () => {
            this.button.style.transform = 'translateY(0)';
            this.button.style.boxShadow = '0 4px 15px rgba(0,0,0,0.2)';
        });
    }

    toggleButton() {
        if (window.pageYOffset > 300) {
            this.button.style.opacity = '1';
            this.button.style.visibility = 'visible';
        } else {
            this.button.style.opacity = '0';
            this.button.style.visibility = 'hidden';
        }
    }

    scrollToTop() {
        window.scrollTo({
            top: 0,
            behavior: 'smooth'
        });
    }
}

// Инициализация после загрузки DOM
document.addEventListener('DOMContentLoaded', function() {
    new ScrollToTop();
});