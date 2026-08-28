# ACTIONS.md - Step-by-Step Checklist

Complete this checklist to master the 7 Levels of Claude Code Frontend Design.

## Phase 1: Setup (15 min)

- [ ] Clone this repo / copy the project files
- [ ] Run `npm install` to get dependencies
- [ ] Run `npm run dev` to start the dev server
- [ ] Open `http://localhost:3000` and verify the Argus demo loads
- [ ] Open `templates/level-1-basic.html` in a browser to see what NOT to do
- [ ] Compare Level 1 vs Level 4 vs Level 5 vs the final `src/index.html`

## Phase 2: Install Skills in Claude Code (10 min)

- [ ] Open Claude Code in your project directory
- [ ] Install the UIUX Pro Max skill: copy `skills/uiux-promax.md` content
- [ ] Install the Site Teardown skill: copy `skills/site-teardown.md` content
- [ ] Install the Component Scout skill: copy `skills/component-scout.md` content
- [ ] Verify skills load by asking: "What design anti-slop rules should I follow?"

## Phase 3: Level 1 - Build Your First Prompt (20 min)

- [ ] In Claude Code, prompt: "Create a landing page for [YOUR APP NAME], a [description]"
- [ ] Use plan mode to go through the design decisions
- [ ] Build it and look at the output
- [ ] Identify the problems (purple gradients? generic layout? default fonts?)
- [ ] Write down 3 specific things you'd change

## Phase 4: Level 2 - Use Skills to Improve (20 min)

- [ ] Load the UIUX Pro Max skill
- [ ] Prompt: "Redesign this landing page using the UIUX Pro Max skill"
- [ ] Compare the output to Level 1
- [ ] Note what improved (typography, color, layout, anti-slop)

## Phase 5: Level 3 - Become a Visual Director (30 min)

- [ ] Browse these sites for inspiration:
  - [ ] awwwards.com
  - [ ] godly.website
  - [ ] Pinterest (search "[your niche] landing page")
  - [ ] dribbble.com (search "[your niche] web design")
- [ ] Take screenshots of 3-5 designs you like
- [ ] Drop screenshots into Claude Code: "Match this visual style"
- [ ] Compare the output to Level 2

## Phase 6: Level 4 - Learn to Clone (45 min)

- [ ] Pick one website from your inspiration list
- [ ] Run the teardown script:
  ```bash
  python scripts/teardown.py https://example.com --output designs/my-reference/
  ```
- [ ] Read the generated `design-tokens.md`
- [ ] Give Claude Code the HTML: "Here's the HTML. Take a look at the CSS and JS files. Use the site teardown skill."
- [ ] Ask Claude Code: "How did they do [specific effect]?"
- [ ] Clone the site as a template
- [ ] Compare to just using screenshots (Level 3)

## Phase 7: Level 5 - Add Original Character (1+ hours)

- [ ] Generate AI art for your hero section:
  - [ ] Use MidJourney, DALL-E, or Kling for concept art
  - [ ] Prompt should tie into your product's story ("visual storytelling")
  - [ ] Download and add to your `assets/` directory
- [ ] Add the image as your hero background
- [ ] Browse 21st.dev for unique components:
  - [ ] Find a button design you like
  - [ ] Find a card layout you like
  - [ ] Integrate them with Claude Code
- [ ] Add polish:
  - [ ] Loading animation
  - [ ] Scroll-triggered counter animations
  - [ ] Ticker/marquee section dividers
  - [ ] Custom Google Fonts (not system defaults)
  - [ ] Hover states on all interactive elements
- [ ] (Optional) Generate a video background with Kling 3.0:
  - [ ] Use your hero image as the starting frame
  - [ ] Keep motion subtle (15 seconds, looping)
  - [ ] Desktop: video, Mobile: still image fallback

## Phase 8: Level 6 - Visual Tools (30 min)

- [ ] Open Google Stitch (stitch.withgoogle.com)
- [ ] Upload screenshots of your current design
- [ ] Ask Stitch to generate redesign variants
- [ ] Bring the best ideas back to Claude Code
- [ ] (Optional) Try Figma, paper.design, or pencil.dev for visual editing

## Phase 9: Final Polish Checklist

- [ ] No purple/blue gradients anywhere
- [ ] Custom font pairing loaded from Google Fonts
- [ ] At least 3 different section layouts (not all the same grid)
- [ ] Loading/entrance animations present
- [ ] All buttons have hover + focus states
- [ ] Scroll progress bar at top
- [ ] Mobile responsive (test on phone or DevTools)
- [ ] At least one unique visual element (custom art, animation, ticker)
- [ ] Console has no errors
- [ ] Page loads in under 3 seconds

## Phase 10: Deploy

- [ ] Build: `npm run build`
- [ ] Deploy to Vercel: `vercel --prod`
- [ ] Test on mobile
- [ ] Share and get feedback
