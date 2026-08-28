import type { Variants, Transition } from "framer-motion";

// Check for reduced motion preference
const prefersReducedMotion =
  typeof window !== "undefined" &&
  window.matchMedia("(prefers-reduced-motion: reduce)").matches;

// Base transition
const smooth: Transition = {
  duration: prefersReducedMotion ? 0 : 0.6,
  ease: [0.22, 1, 0.36, 1],
};

// Fade up — for section content
export const fadeUp: Variants = {
  hidden: {
    opacity: 0,
    y: prefersReducedMotion ? 0 : 20,
  },
  visible: {
    opacity: 1,
    y: 0,
    transition: smooth,
  },
};

// Fade in — for overlays, backgrounds
export const fadeIn: Variants = {
  hidden: { opacity: 0 },
  visible: {
    opacity: 1,
    transition: { duration: prefersReducedMotion ? 0 : 0.4 },
  },
};

// Scale up — for cards, modals
export const scaleUp: Variants = {
  hidden: {
    opacity: 0,
    scale: prefersReducedMotion ? 1 : 0.95,
  },
  visible: {
    opacity: 1,
    scale: 1,
    transition: smooth,
  },
};

// Stagger children — for lists, grids
export const staggerContainer: Variants = {
  hidden: { opacity: 0 },
  visible: {
    opacity: 1,
    transition: {
      staggerChildren: prefersReducedMotion ? 0 : 0.1,
      delayChildren: prefersReducedMotion ? 0 : 0.1,
    },
  },
};

// Slide in from left
export const slideLeft: Variants = {
  hidden: {
    opacity: 0,
    x: prefersReducedMotion ? 0 : -30,
  },
  visible: {
    opacity: 1,
    x: 0,
    transition: smooth,
  },
};

// Slide in from right
export const slideRight: Variants = {
  hidden: {
    opacity: 0,
    x: prefersReducedMotion ? 0 : 30,
  },
  visible: {
    opacity: 1,
    x: 0,
    transition: smooth,
  },
};

// Hover lift — for interactive cards
export const hoverLift = {
  whileHover: prefersReducedMotion
    ? {}
    : {
        y: -2,
        transition: { duration: 0.2 },
      },
  whileTap: prefersReducedMotion
    ? {}
    : {
        scale: 0.98,
        transition: { duration: 0.1 },
      },
};

// Viewport trigger settings
export const viewportOnce = {
  once: true,
  margin: "-50px" as const,
};
