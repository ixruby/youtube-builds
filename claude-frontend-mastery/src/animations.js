/**
 * ARGUS - Animations & Interactions
 * ==================================
 * Techniques demonstrated:
 * - Loading screen with timed reveal (Level 5)
 * - Scroll progress bar (Level 5)
 * - Staggered entrance animations (Level 4 - cloned from pro sites)
 * - Scroll-triggered counter animations (Level 5)
 * - Navbar blur on scroll (Level 4 - cloned technique)
 * - Mobile menu toggle
 * - Waitlist form handler
 */

// ==========================================
// Loading Screen
// ==========================================
document.addEventListener('DOMContentLoaded', () => {
  const loadingScreen = document.getElementById('loadingScreen');

  // Hide loading screen after animation completes
  setTimeout(() => {
    loadingScreen.classList.add('hidden');

    // Trigger hero entrance animations after load
    setTimeout(() => {
      triggerHeroAnimations();
    }, 200);
  }, 1800);
});

// ==========================================
// Hero Entrance Animations (Staggered)
// ==========================================
function triggerHeroAnimations() {
  const animateElements = document.querySelectorAll('.animate-in');

  animateElements.forEach((el) => {
    const delay = parseInt(el.getAttribute('data-delay') || '0') * 150;
    setTimeout(() => {
      el.classList.add('visible');
    }, delay);
  });
}

// ==========================================
// Scroll Progress Bar
// ==========================================
window.addEventListener('scroll', () => {
  const scrollProgress = document.getElementById('scrollProgress');
  const scrollTop = window.scrollY;
  const docHeight = document.documentElement.scrollHeight - window.innerHeight;
  const scrollPercent = (scrollTop / docHeight) * 100;
  scrollProgress.style.width = scrollPercent + '%';
});

// ==========================================
// Navbar: Blur on Scroll
// ==========================================
const nav = document.getElementById('nav');
let lastScroll = 0;

window.addEventListener('scroll', () => {
  const currentScroll = window.scrollY;

  if (currentScroll > 50) {
    nav.classList.add('scrolled');
  } else {
    nav.classList.remove('scrolled');
  }

  lastScroll = currentScroll;
});

// ==========================================
// Scroll-Triggered Animations (IntersectionObserver)
// ==========================================
const scrollObserver = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add('visible');

        // If it's a counter, trigger the count animation
        if (entry.target.querySelector('.stat-number')) {
          animateCounter(entry.target.querySelector('.stat-number'));
        }

        scrollObserver.unobserve(entry.target);
      }
    });
  },
  {
    threshold: 0.15,
    rootMargin: '0px 0px -50px 0px',
  }
);

// Observe all scroll-animated elements
document.querySelectorAll('.animate-scroll').forEach((el) => {
  scrollObserver.observe(el);
});

// ==========================================
// Animated Counters
// ==========================================
function animateCounter(el) {
  const target = parseInt(el.getAttribute('data-target'));
  const suffix = el.getAttribute('data-suffix') || '';
  const duration = 2000; // 2 seconds
  const startTime = performance.now();

  function update(currentTime) {
    const elapsed = currentTime - startTime;
    const progress = Math.min(elapsed / duration, 1);

    // Ease-out cubic for smooth deceleration
    const eased = 1 - Math.pow(1 - progress, 3);
    const current = Math.floor(eased * target);

    // Format large numbers
    if (target >= 1000000) {
      el.textContent = (current / 1000000).toFixed(1) + 'M' + suffix;
    } else if (target >= 1000) {
      el.textContent = current.toLocaleString() + suffix;
    } else {
      el.textContent = current + suffix;
    }

    if (progress < 1) {
      requestAnimationFrame(update);
    } else {
      // Final value
      if (target >= 1000000) {
        el.textContent = (target / 1000000).toFixed(0) + 'M' + suffix;
      } else if (target >= 1000) {
        el.textContent = target.toLocaleString() + suffix;
      } else {
        el.textContent = target + suffix;
      }
    }
  }

  requestAnimationFrame(update);
}

// ==========================================
// Mobile Menu Toggle
// ==========================================
const mobileToggle = document.getElementById('mobileToggle');
const mobileMenu = document.getElementById('mobileMenu');

if (mobileToggle && mobileMenu) {
  mobileToggle.addEventListener('click', () => {
    mobileMenu.classList.toggle('active');
  });

  // Close menu when clicking a link
  mobileMenu.querySelectorAll('a').forEach((link) => {
    link.addEventListener('click', () => {
      mobileMenu.classList.remove('active');
    });
  });
}

// ==========================================
// Smooth Scroll for Anchor Links
// ==========================================
document.querySelectorAll('a[href^="#"]').forEach((anchor) => {
  anchor.addEventListener('click', (e) => {
    const targetId = anchor.getAttribute('href');
    if (targetId === '#') return;

    const targetEl = document.querySelector(targetId);
    if (targetEl) {
      e.preventDefault();
      targetEl.scrollIntoView({
        behavior: 'smooth',
        block: 'start',
      });
    }
  });
});

// ==========================================
// Waitlist Form Handler
// ==========================================
function handleWaitlist(event) {
  event.preventDefault();

  const email = document.getElementById('waitlistEmail').value;
  const form = document.getElementById('waitlistForm');
  const success = document.getElementById('waitlistSuccess');

  if (email) {
    // In production, send to your backend API
    console.log('Waitlist signup:', email);

    // Show success message
    form.style.display = 'none';
    success.style.display = 'block';

    // Store locally for demo purposes
    const waitlist = JSON.parse(localStorage.getItem('argus_waitlist') || '[]');
    waitlist.push({ email, timestamp: new Date().toISOString() });
    localStorage.setItem('argus_waitlist', JSON.stringify(waitlist));
  }

  return false;
}

// Make handleWaitlist available globally
window.handleWaitlist = handleWaitlist;

// ==========================================
// Cursor Glow Effect (Optional Premium Touch)
// ==========================================
const hero = document.getElementById('hero');
if (hero) {
  hero.addEventListener('mousemove', (e) => {
    const rect = hero.getBoundingClientRect();
    const x = e.clientX - rect.left;
    const y = e.clientY - rect.top;

    hero.style.setProperty('--mouse-x', x + 'px');
    hero.style.setProperty('--mouse-y', y + 'px');
  });
}

// ==========================================
// Console Easter Egg
// ==========================================
console.log(
  '%c ARGUS %c See What\'s Next ',
  'background: #e67e22; color: #fff; font-weight: bold; padding: 4px 8px; border-radius: 4px 0 0 4px;',
  'background: #0a0a0f; color: #e67e22; font-weight: bold; padding: 4px 8px; border-radius: 0 4px 4px 0; border: 1px solid #e67e22;'
);
console.log('Built with the 7 Levels of Claude Code Frontend Design');
console.log('https://youtu.be/1PXFAFMgdns');
