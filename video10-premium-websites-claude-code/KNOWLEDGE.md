# Key Insights and Design Principles

## Core Philosophy

**"Stop asking Claude to invent everything, and start giving it better ingredients."**

The quality of AI-generated websites is directly proportional to the quality of inputs, not the cleverness of prompts. Claude is an excellent implementer but a mediocre inventor of visual taste.

## Design Principles

### 1. Implementation Over Invention
- Claude excels at recreating high-quality components, not imagining them
- Feed it references, not descriptions
- "Take this high-quality component and recreate it" beats "Build me something cool" every time

### 2. The Unification Principle
- Individual components from different sources will not automatically feel cohesive
- The normalization step is critical: same spacing system, same typography logic, same button treatment, same shadows, same corner radius, same rhythm
- A site that looks like "five different designers built five different sections" is worse than a mediocre but consistent design

### 3. Believability Equals Premium
- Generic placeholder copy instantly kills a premium feel
- Real, product-specific content is what makes a site feel premium
- Content fit matters more than visual polish

### 4. The One Visual Moment
- What separates average websites from memorable ones is not the layout -- it is that one standout visual moment
- A single high-quality hero video background or scroll-reveal animation can make an entire site feel 10x more expensive
- You do not need motion everywhere -- one or two well-placed moments are enough

### 5. Performance is Non-Negotiable
- Heavy videos and excessive motion cause lag
- Claude can solve performance problems: frame extraction, preloading, compression, efficient scroll-binding
- For WordPress: use Airlift (free plugin) as the final optimization layer for 90+ PageSpeed scores

## Workflow Tips

### Component Sourcing
- Use 21st.dev for pre-built premium components
- Many component libraries now include Claude-ready prompts -- use them
- Pick components that each solve a specific section: hero, features, testimonials, pricing, CTA, footer
- Do NOT try to find one source for everything -- mix and match, then normalize

### The Normalization Prompt Pattern
When unifying components, tell Claude:
- "Make the whole site feel like one single brand"
- Specify: spacing system, typography logic, button treatment, shadows, corner radius, overall rhythm
- This is not optional -- it is what removes the "assembled by AI" feeling

### Animation Strategy
- Start with AI-generated still images, then convert to short video loops
- For hero sections: centered, high-quality video behind headline with masking gradient
- For scroll sections: frame-by-frame reveal tied to scroll position with text transitions
- If animation feels choppy, tell Claude to optimize -- it knows how to extract frames, preload, compress

### Content Strategy
- Write content AFTER structure and design are solid
- Have Claude rewrite content around the specific product
- The site becomes believable when content matches the design intent

## Anti-Patterns to Avoid

1. **Starting from a blank prompt** -- This is the #1 cause of bad AI websites
2. **Describing visual design in words** -- Show, don't tell; use reference components
3. **Skipping normalization** -- Assembled components without unification look worse than simple designs
4. **Over-animating** -- One or two standout moments beat motion everywhere
5. **Ignoring performance** -- A beautiful site that loads slowly feels cheap
6. **Using placeholder content** -- Generic copy kills premium feel instantly
