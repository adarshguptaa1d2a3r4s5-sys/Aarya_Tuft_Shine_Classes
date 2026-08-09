// =========================================================
// Aarya Tuft Shine Classes — Custom JavaScript
// =========================================================

document.addEventListener('DOMContentLoaded', function () {

    /* ---------- Page Loader ---------- */
    const loader = document.getElementById('page-loader');
    window.addEventListener('load', function () {
        setTimeout(function () {
            if (loader) loader.classList.add('loaded');
        }, 300);
    });

    /* ---------- Navbar scroll effect ---------- */
    const navbar = document.getElementById('mainNavbar');
    function handleScroll() {
        if (window.scrollY > 60) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }
    }
    window.addEventListener('scroll', handleScroll);
    handleScroll();

    /* ---------- Simple scroll-reveal animation (AOS-lite) ---------- */
    const animatedEls = document.querySelectorAll('[data-aos]');
    const observer = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
            if (entry.isIntersecting) {
                const delay = entry.target.getAttribute('data-aos-delay') || 0;
                setTimeout(function () {
                    entry.target.classList.add('aos-animate');
                }, parseInt(delay, 10));
                observer.unobserve(entry.target);
            }
        });
    }, { threshold: 0.15 });
    animatedEls.forEach(function (el) { observer.observe(el); });

    /* ---------- Animated counters on Home hero ---------- */
    const counters = document.querySelectorAll('.counter');
    const counterObserver = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
            if (entry.isIntersecting) {
                animateCounter(entry.target);
                counterObserver.unobserve(entry.target);
            }
        });
    }, { threshold: 0.5 });
    counters.forEach(function (el) { counterObserver.observe(el); });

    function animateCounter(el) {
        const raw = el.textContent.trim();
        const numMatch = raw.match(/\d+/);
        if (!numMatch) return;
        const target = parseInt(numMatch[0], 10);
        const suffix = raw.replace(/\d+/, '');
        let current = 0;
        const duration = 1200;
        const stepTime = Math.max(Math.floor(duration / target), 15);
        const timer = setInterval(function () {
            current += 1;
            el.textContent = current + suffix;
            if (current >= target) {
                el.textContent = target + suffix;
                clearInterval(timer);
            }
        }, stepTime);
    }

    /* ---------- Auto-dismiss alerts after 5 seconds ---------- */
    document.querySelectorAll('.alert').forEach(function (alertEl) {
        setTimeout(function () {
            const bsAlert = bootstrap.Alert.getOrCreateInstance(alertEl);
            if (bsAlert) bsAlert.close();
        }, 5000);
    });

    /* ---------- Mobile number: digits only ---------- */
    const mobileInput = document.querySelector('input[name="mobile_number"]');
    if (mobileInput) {
        mobileInput.addEventListener('input', function () {
            this.value = this.value.replace(/\D/g, '').slice(0, 10);
        });
    }

    /* ---------- Smooth scroll for in-page anchor links ---------- */
    document.querySelectorAll('a[href*="#"]').forEach(function (anchor) {
        anchor.addEventListener('click', function (e) {
            const hrefParts = this.getAttribute('href').split('#');
            const hash = hrefParts[1];
            if (!hash) return;
            const targetEl = document.getElementById(hash);
            const samePage = hrefParts[0] === '' || window.location.pathname.endsWith(hrefParts[0]);
            if (targetEl && samePage) {
                e.preventDefault();
                targetEl.scrollIntoView({ behavior: 'smooth', block: 'start' });
                const navCollapse = document.getElementById('navbarNav');
                if (navCollapse && navCollapse.classList.contains('show')) {
                    bootstrap.Collapse.getOrCreateInstance(navCollapse).hide();
                }
            }
        });
    });

});
