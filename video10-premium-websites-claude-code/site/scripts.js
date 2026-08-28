/**
 * Premium Website Scripts
 * Demonstrates: scroll-reveal, scroll-tied animation, nav transitions, performance optimization
 */

(function () {
  'use strict';

  // ============================
  // Intersection Observer: Reveal on Scroll
  // ============================
  const revealObserver = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry, index) => {
        if (entry.isIntersecting) {
          // Stagger siblings
          const siblings = entry.target.parentElement.querySelectorAll('.reveal');
          const siblingIndex = Array.from(siblings).indexOf(entry.target);
          const delay = siblingIndex * 0.1;

          entry.target.style.transitionDelay = `${delay}s`;
          entry.target.classList.add('visible');
          revealObserver.unobserve(entry.target);
        }
      });
    },
    {
      threshold: 0.15,
      rootMargin: '0px 0px -40px 0px',
    }
  );

  document.querySelectorAll('.reveal').forEach((el) => {
    revealObserver.observe(el);
  });

  // ============================
  // Navigation: Scroll-aware background
  // ============================
  const nav = document.getElementById('nav');
  let lastScrollY = 0;
  let ticking = false;

  function updateNav() {
    if (window.scrollY > 60) {
      nav.classList.add('scrolled');
    } else {
      nav.classList.remove('scrolled');
    }
    ticking = false;
  }

  window.addEventListener('scroll', () => {
    lastScrollY = window.scrollY;
    if (!ticking) {
      window.requestAnimationFrame(updateNav);
      ticking = true;
    }
  });

  // ============================
  // Scroll Showcase: Step-based scroll animation
  // ============================
  const scrollSteps = document.querySelectorAll('.scroll-step');
  const scrollFrames = document.querySelectorAll('.scroll-visual-frame');
  const scrollSection = document.querySelector('.scroll-showcase');

  if (scrollSection && scrollSteps.length > 0) {
    const stepObserver = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            const stepIndex = parseInt(entry.target.dataset.step, 10);

            // Update active step
            scrollSteps.forEach((s) => s.classList.remove('active'));
            entry.target.classList.add('active');

            // Update active frame
            scrollFrames.forEach((f) => f.classList.remove('active'));
            const targetFrame = document.querySelector(
              `.scroll-visual-frame[data-frame="${stepIndex}"]`
            );
            if (targetFrame) {
              targetFrame.classList.add('active');
            }
          }
        });
      },
      {
        threshold: 0.6,
        rootMargin: '-20% 0px -20% 0px',
      }
    );

    scrollSteps.forEach((step) => {
      stepObserver.observe(step);
    });

    // Set first step active by default
    scrollSteps[0].classList.add('active');
  }

  // ============================
  // Mobile menu toggle
  // ============================
  const mobileToggle = document.getElementById('mobileToggle');
  const navLinks = document.querySelector('.nav-links');

  if (mobileToggle && navLinks) {
    mobileToggle.addEventListener('click', () => {
      const isOpen = navLinks.style.display === 'flex';
      navLinks.style.display = isOpen ? 'none' : 'flex';
      navLinks.style.flexDirection = 'column';
      navLinks.style.position = 'absolute';
      navLinks.style.top = '100%';
      navLinks.style.left = '0';
      navLinks.style.right = '0';
      navLinks.style.background = 'rgba(10, 10, 10, 0.95)';
      navLinks.style.padding = '24px';
      navLinks.style.gap = '16px';
      navLinks.style.borderBottom = '1px solid rgba(255,255,255,0.08)';
    });
  }

  // ============================
  // Smooth scroll for anchor links
  // ============================
  document.querySelectorAll('a[href^="#"]').forEach((anchor) => {
    anchor.addEventListener('click', (e) => {
      e.preventDefault();
      const target = document.querySelector(anchor.getAttribute('href'));
      if (target) {
        target.scrollIntoView({
          behavior: 'smooth',
          block: 'start',
        });
        // Close mobile menu if open
        if (navLinks && window.innerWidth <= 768) {
          navLinks.style.display = 'none';
        }
      }
    });
  });

  // ============================
  // Performance: Lazy load video
  // ============================
  const heroVideo = document.querySelector('.hero-video');
  if (heroVideo) {
    // If video source doesn't exist or fails, the CSS gradient fallback handles it
    heroVideo.addEventListener('error', () => {
      heroVideo.style.display = 'none';
    });
  }

  // ============================
  // Performance: Reduce motion for users who prefer it
  // ============================
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    document.querySelectorAll('.animate-in').forEach((el) => {
      el.style.animation = 'none';
      el.style.opacity = '1';
      el.style.transform = 'none';
    });
    document.querySelectorAll('.reveal').forEach((el) => {
      el.style.transition = 'none';
      el.style.opacity = '1';
      el.style.transform = 'none';
    });
  }
})();
