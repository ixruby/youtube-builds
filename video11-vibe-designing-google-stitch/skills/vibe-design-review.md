# Skill: Vibe Design Review

When the user asks to "review the design", "check design consistency",
"validate against design system", or similar:

## Steps

1. Locate the design.md in the project root (or ask user for its path)

2. Run the validation script:
   ```bash
   python scripts/validate-design-system.py design.md ./src
   ```

3. Report findings:
   - Colors that match the design system (PASS)
   - Colors used that are NOT in the design system (WARNING)
   - Design colors not yet used (NOTE)
   - Font consistency check
   - Overall pass/fail status

4. If issues found, suggest fixes:
   - For off-palette colors: suggest the nearest design system color
   - For missing fonts: suggest adding the font import
   - For unused design colors: note which components could use them

5. If no design.md exists:
   - Ask if the user wants to create one from the current code
   - Extract colors, fonts, and spacing from existing files
   - Generate a design.md template pre-filled with current values
   - This creates a retroactive design system from existing code

## When to Trigger

- Before any major visual refactor
- After importing a new Stitch export
- When the user reports "it doesn't look right"
- As part of a pre-deployment review
