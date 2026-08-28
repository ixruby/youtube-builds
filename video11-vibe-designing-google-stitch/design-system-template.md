# Design System Template (design.md)

Use this template as a starting point for any project. Fill in your values,
then pass this to any AI coding agent as the design blueprint.

---

## Overview

**Project:** [Project Name]
**Type:** [Web App / Mobile App / Dashboard / Landing Page]
**Description:** [1-2 sentence description of what this app does]
**Target Audience:** [Who uses this]

## Color Palette

### Primary Colors
| Name | Hex | Usage |
|------|-----|-------|
| Primary | #000000 | Main brand color, primary buttons |
| Secondary | #000000 | Secondary actions, accents |
| Accent | #000000 | Highlights, notifications, badges |

### Neutral Colors
| Name | Hex | Usage |
|------|-----|-------|
| Background | #000000 | Page background |
| Surface | #000000 | Card/panel backgrounds |
| Border | #000000 | Dividers, borders |
| Text Primary | #000000 | Headings, body text |
| Text Secondary | #000000 | Captions, labels, muted text |

### Semantic Colors
| Name | Hex | Usage |
|------|-----|-------|
| Success | #22C55E | Success states, confirmations |
| Warning | #EAB308 | Warnings, caution states |
| Error | #EF4444 | Errors, destructive actions |
| Info | #3B82F6 | Informational messages |

## Typography

| Element | Font | Size | Weight | Line Height |
|---------|------|------|--------|-------------|
| H1 | [Font] | 36px | 700 | 1.2 |
| H2 | [Font] | 28px | 600 | 1.3 |
| H3 | [Font] | 22px | 600 | 1.3 |
| H4 | [Font] | 18px | 500 | 1.4 |
| Body | [Font] | 16px | 400 | 1.5 |
| Small | [Font] | 14px | 400 | 1.5 |
| Caption | [Font] | 12px | 400 | 1.4 |

## Spacing Scale

| Token | Value | Usage |
|-------|-------|-------|
| xs | 4px | Tight spacing, icon gaps |
| sm | 8px | Compact elements |
| md | 16px | Default spacing |
| lg | 24px | Section gaps |
| xl | 32px | Major sections |
| 2xl | 48px | Page-level spacing |
| 3xl | 64px | Hero sections |

## Border Radius

| Token | Value | Usage |
|-------|-------|-------|
| none | 0px | Sharp edges |
| sm | 4px | Subtle rounding |
| md | 8px | Default rounding |
| lg | 12px | Cards, panels |
| xl | 16px | Large containers |
| full | 9999px | Circles, pills |

## Shadows

| Token | Value | Usage |
|-------|-------|-------|
| sm | 0 1px 2px rgba(0,0,0,0.05) | Subtle elevation |
| md | 0 4px 6px rgba(0,0,0,0.1) | Cards |
| lg | 0 10px 15px rgba(0,0,0,0.1) | Modals, dropdowns |
| xl | 0 20px 25px rgba(0,0,0,0.1) | Floating elements |

## Components

### Buttons
- **Primary:** [Background] bg, white text, rounded-md, px-4 py-2
- **Secondary:** transparent bg, [Primary] border, [Primary] text
- **Ghost:** transparent bg, no border, [Primary] text
- **Destructive:** [Error] bg, white text

### Cards
- Background: [Surface] color
- Border: 1px solid [Border] color
- Border radius: lg
- Padding: lg
- Shadow: md

### Navigation
- Style: [Sidebar / Top bar / Tabs / Bottom nav]
- Active indicator: [Underline / Background highlight / Left border]
- Icons: [Yes/No], Size: [20px]

### Forms
- Input height: 40px
- Input padding: sm md
- Border: 1px solid [Border]
- Focus ring: 2px [Primary] with offset
- Label position: [Above / Inline / Floating]

## Screens

### Screen 1: [Name]
- **Purpose:** [What this screen does]
- **Layout:** [Sidebar + main / Full width / Grid]
- **Key Elements:**
  - [Element 1]
  - [Element 2]
  - [Element 3]
- **Interactions:** [Hover states, click actions, animations]
- **Data:** [What data is displayed, where it comes from]

### Screen 2: [Name]
- **Purpose:**
- **Layout:**
- **Key Elements:**
- **Interactions:**
- **Data:**

(Add more screens as needed)

## Responsive Behavior

| Breakpoint | Width | Layout Changes |
|------------|-------|----------------|
| Mobile | < 640px | [Stack to single column, hide sidebar, bottom nav] |
| Tablet | 640-1024px | [Collapsible sidebar, 2-column grid] |
| Desktop | > 1024px | [Full layout, expanded sidebar, 3+ column grid] |

## Animations

| Element | Animation | Duration | Trigger |
|---------|-----------|----------|---------|
| [Element] | [fade-in / slide-up / pulse] | [300ms] | [on-load / on-hover / on-click] |

## Assets

- **Icons:** [Lucide / Heroicons / Custom]
- **Images:** [Source / AI generated / Stock]
- **Fonts:** [Google Fonts / Custom / System]
