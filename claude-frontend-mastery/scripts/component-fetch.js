#!/usr/bin/env node
/**
 * Component Fetch Script
 * ======================
 * Quick-reference tool for finding UI components from community sources.
 * Generates search URLs and component recommendations for Claude Code.
 *
 * Usage:
 *   node component-fetch.js <component-type>
 *
 * Example:
 *   node component-fetch.js button
 *   node component-fetch.js carousel
 *   node component-fetch.js "glass card"
 */

const componentType = process.argv.slice(2).join(" ") || "button";

const sources = {
  "21st.dev": {
    base: "https://21st.dev",
    description: "Curated React + Tailwind components",
    categories: [
      "buttons", "cards", "carousels", "scroll-areas", "navigation",
      "menus", "images", "hooks", "maps", "inputs", "modals"
    ]
  },
  "CodePen": {
    base: "https://codepen.io/search/pens",
    searchUrl: (query) => `https://codepen.io/search/pens?q=${encodeURIComponent(query)}&depth=everything`,
    description: "Creative CSS/JS animations and effects"
  },
  "shadcn/ui": {
    base: "https://ui.shadcn.com/docs/components",
    description: "Accessible React components (Radix + Tailwind)",
    categories: [
      "accordion", "alert", "avatar", "badge", "button", "calendar",
      "card", "carousel", "checkbox", "dialog", "dropdown-menu",
      "hover-card", "input", "label", "menubar", "navigation-menu",
      "popover", "progress", "radio-group", "scroll-area", "select",
      "separator", "sheet", "skeleton", "slider", "switch", "table",
      "tabs", "textarea", "toast", "toggle", "tooltip"
    ]
  },
  "Aceternity UI": {
    base: "https://ui.aceternity.com/components",
    description: "Animated Tailwind components for landing pages",
    categories: [
      "3d-card", "aurora-background", "background-beams", "bento-grid",
      "card-hover-effect", "floating-navbar", "glowing-stars",
      "hero-highlight", "infinite-moving-cards", "lamp-effect",
      "meteor-effect", "moving-border", "parallax-scroll",
      "sparkles", "spotlight", "text-generate-effect", "wavy-background"
    ]
  },
  "Magic UI": {
    base: "https://magicui.design",
    description: "Animated components for landing pages",
    categories: [
      "animated-beam", "animated-list", "border-beam", "confetti",
      "dock", "globe", "marquee", "meteors", "number-ticker",
      "orbiting-circles", "particles", "ripple", "shimmer-button",
      "sparkles-text", "typing-animation", "word-pull-up"
    ]
  }
};

// Component enhancement recipes
const recipes = {
  button: {
    name: "Premium Button",
    css: `
/* Gradient border button with glow */
.btn-premium {
  position: relative;
  padding: 12px 32px;
  background: transparent;
  border: 1px solid rgba(255, 140, 50, 0.3);
  color: #fff;
  font-weight: 500;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.3s ease;
}
.btn-premium:hover {
  border-color: rgba(255, 140, 50, 0.8);
  box-shadow: 0 0 20px rgba(255, 140, 50, 0.3);
  transform: translateY(-2px);
}`,
    tip: "Never use gradient fills on buttons. Use gradient borders or single-color fills with glow hover."
  },
  card: {
    name: "Glassmorphism Card",
    css: `
/* Glassmorphism card with hover lift */
.card-glass {
  background: rgba(255, 255, 255, 0.05);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 16px;
  padding: 32px;
  transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
}
.card-glass:hover {
  transform: translateY(-8px);
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.4);
  border-color: rgba(255, 255, 255, 0.2);
}`,
    tip: "Use glassmorphism sparingly -- 2-3 cards max. Add a colorful background behind them for the effect to work."
  },
  hero: {
    name: "Asymmetric Hero",
    css: `
/* Asymmetric hero with staggered load animation */
.hero {
  display: grid;
  grid-template-columns: 1fr 1fr;
  min-height: 100vh;
  padding: 0 5vw;
  align-items: center;
  gap: 4rem;
}
.hero-text { animation: slideInLeft 0.8s ease-out; }
.hero-visual { animation: fadeIn 1.2s ease-out 0.3s both; }

@keyframes slideInLeft {
  from { opacity: 0; transform: translateX(-40px); }
  to { opacity: 1; transform: translateX(0); }
}
@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}`,
    tip: "Never center-align a hero. Put text on one side, visual on the other. Leave negative space."
  },
  ticker: {
    name: "Marquee Ticker",
    css: `
/* Infinite scrolling ticker / marquee */
.ticker {
  overflow: hidden;
  white-space: nowrap;
  border-top: 1px solid rgba(255,255,255,0.1);
  border-bottom: 1px solid rgba(255,255,255,0.1);
  padding: 16px 0;
}
.ticker-content {
  display: inline-block;
  animation: ticker 20s linear infinite;
}
@keyframes ticker {
  from { transform: translateX(0); }
  to { transform: translateX(-50%); }
}`,
    tip: "Use tickers as section dividers. They add movement without being distracting."
  },
  counter: {
    name: "Animated Counter",
    js: `
/* Scroll-triggered counter animation */
function animateCounter(el, target, duration = 2000) {
  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        let start = 0;
        const step = target / (duration / 16);
        const timer = setInterval(() => {
          start += step;
          if (start >= target) {
            el.textContent = target.toLocaleString();
            clearInterval(timer);
          } else {
            el.textContent = Math.floor(start).toLocaleString();
          }
        }, 16);
        observer.unobserve(el);
      }
    });
  });
  observer.observe(el);
}`,
    tip: "Counters add 'weight' to a page. Use them for social proof numbers."
  }
};

// Main output
console.log(`
${"=".repeat(50)}
  COMPONENT SCOUT: "${componentType}"
${"=".repeat(50)}
`);

// Search URLs
console.log("SEARCH THESE SOURCES:");
console.log("-".repeat(40));
for (const [name, source] of Object.entries(sources)) {
  const searchUrl = source.searchUrl
    ? source.searchUrl(componentType)
    : `${source.base} (browse: ${componentType})`;
  console.log(`  ${name}: ${searchUrl}`);
  console.log(`    ${source.description}`);

  // Check if category matches
  if (source.categories) {
    const matches = source.categories.filter(c =>
      c.toLowerCase().includes(componentType.toLowerCase()) ||
      componentType.toLowerCase().includes(c.toLowerCase())
    );
    if (matches.length > 0) {
      console.log(`    Matching categories: ${matches.join(", ")}`);
    }
  }
  console.log();
}

// Check for a recipe
const recipeKey = Object.keys(recipes).find(k =>
  componentType.toLowerCase().includes(k)
);
if (recipeKey) {
  const recipe = recipes[recipeKey];
  console.log(`\nQUICK RECIPE: ${recipe.name}`);
  console.log("-".repeat(40));
  if (recipe.css) console.log(recipe.css);
  if (recipe.js) console.log(recipe.js);
  console.log(`\nTIP: ${recipe.tip}`);
}

console.log(`
${"=".repeat(50)}
  Copy any of the above into Claude Code
  to integrate components into your project.
${"=".repeat(50)}
`);
