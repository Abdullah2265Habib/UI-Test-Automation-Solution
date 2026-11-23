---
name: NovaStore
description: An industrial-design product catalogue you can order from.
colors:
  signal-orange: "#C8481A"
  signal-orange-deep: "#B03D13"
  status-green: "#3E8E5A"
  status-green-text: "#2B6A41"
  alarm-red: "#B3261E"
  charcoal-body: "#1F1F1E"
  graphite: "#2B2A28"
  graphite-soft: "#3D3C39"
  slate-text: "#5E5C57"
  appliance-grey: "#E2E2E0"
  plastic-mid: "#D3D3CF"
  aluminium: "#F5F5F3"
  aluminium-sunk: "#ECECEA"
  rule: "#CACAC5"
  rule-strong: "#BEBAB1"
  band-text: "#ECEAE5"
  band-text-muted: "#A9A59D"
  white: "#FFFFFF"
  black: "#000000"
  placeholder: "#77736C"
  tick-grey: "#8F8B83"
  grille-dot: "#6B6862"
  success-tint: "#DDEBDF"
  success-border: "#A9CDB2"
  success-ink: "#1F4A2D"
  error-tint: "#F5DEDB"
  error-border: "#E4ADA7"
  error-ink: "#7A1A14"
  toast-success: "#8FD0A3"
  toast-error: "#F2A49C"
  signal-tint: "#F6DFD4"
typography:
  display:
    fontFamily: "'Schibsted Grotesk', 'Helvetica Neue', Arial, sans-serif"
    fontSize: "clamp(2.6rem, 5.4vw, 4.75rem)"
    fontWeight: 800
    lineHeight: 0.98
    letterSpacing: "-0.035em"
  headline:
    fontFamily: "'Schibsted Grotesk', 'Helvetica Neue', Arial, sans-serif"
    fontSize: "3rem"
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: "-0.035em"
  title:
    fontFamily: "'Schibsted Grotesk', 'Helvetica Neue', Arial, sans-serif"
    fontSize: "1.375rem"
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: "-0.02em"
  body:
    fontFamily: "'Hanken Grotesk', 'Helvetica Neue', Arial, sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.55
  brand:
    fontFamily: "'Schibsted Grotesk', 'Helvetica Neue', Arial, sans-serif"
    fontSize: "1.375rem"
    fontWeight: 800
    letterSpacing: "-0.03em"
  micro:
    fontFamily: "'Hanken Grotesk', 'Helvetica Neue', Arial, sans-serif"
    fontSize: "0.6875rem"
    fontWeight: 600
  code:
    fontFamily: "ui-monospace, 'SF Mono', Menlo, Consolas, monospace"
    fontSize: "0.88em"
  label:
    fontFamily: "'Hanken Grotesk', 'Helvetica Neue', Arial, sans-serif"
    fontSize: "0.875rem"
    fontWeight: 600
    lineHeight: 1.4
  data:
    fontFamily: "'Hanken Grotesk', 'Helvetica Neue', Arial, sans-serif"
    fontSize: "0.875rem"
    fontWeight: 600
    fontFeature: "'tnum' 1"
rounded:
  hairline: "1px"
  needle: "2px"
  plate: "3px"
  key-xs: "5px"
  switch: "8px"
  key: "6px"
  panel: "4px"
  round: "999px"
spacing:
  s1: "4px"
  s2: "8px"
  s3: "12px"
  s4: "16px"
  s5: "24px"
  s6: "32px"
  s7: "48px"
  s8: "64px"
  s9: "96px"
components:
  button-primary:
    backgroundColor: "{colors.signal-orange}"
    textColor: "#FFFFFF"
    rounded: "{rounded.key}"
    height: "44px"
    padding: "0 24px"
    typography: "{typography.label}"
  button-primary-hover:
    backgroundColor: "{colors.signal-orange-deep}"
  button-key:
    backgroundColor: "{colors.aluminium}"
    textColor: "{colors.charcoal-body}"
    rounded: "{rounded.key}"
    height: "44px"
    padding: "0 24px"
  button-dark:
    backgroundColor: "{colors.charcoal-body}"
    textColor: "{colors.band-text}"
    rounded: "{rounded.key}"
    height: "52px"
    padding: "0 32px"
  input:
    backgroundColor: "#FFFFFF"
    textColor: "{colors.charcoal-body}"
    rounded: "{rounded.key}"
    height: "46px"
    padding: "10px 14px"
  product-entry:
    backgroundColor: "{colors.aluminium}"
    textColor: "{colors.charcoal-body}"
    padding: "16px"
  product-plate:
    backgroundColor: "{colors.appliance-grey}"
    rounded: "{rounded.plate}"
  header-band:
    backgroundColor: "{colors.charcoal-body}"
    textColor: "{colors.band-text}"
    height: "64px"
---

# Design System: NovaStore

## Overview

**Creative North Star: "The Appliance Catalogue"**

NovaStore presents every product the way a 1960s–70s industrial-design catalogue presents an appliance. The object is drawn on a grey plate, given a model number, and measured in a spec table. The store never sells with a promo card. The surfaces are the appliance's own materials: grey plastic ground, aluminium panels, and a charcoal body for the header and footer bands. Colour is rationed like controls on a front panel. There is one orange key for the primary action and one green indicator for "on".

Density is moderate and orderly. Entries sit in a ruled grid separated by 1px rules, not floating cards. Numbers that compare (prices in tables, quantities, totals) use tabular figures. Display prices use proportional figures so the decimal point doesn't float. Motion is physical and small: keys travel 2px when pressed, and the hero object settles once on load.

This world was chosen to replace a generic white-card storefront with a blue/purple accent. Rejected directions: the white card grid with a blue call-to-action, and the dark-luxury black-and-gold store.

**Key Characteristics:**
- One signal orange per screen, reserved for the primary action.
- Products are authored SVG drawings in the system palette (synthetic illustrations, no photography).
- A charcoal band frames every page top and bottom.
- Ruled grids and spec tables instead of boxed cards.
- The price filter is a radio tuning scale with an orange needle.

## Colors

A neutral appliance palette with two functional signal colours.

### Primary
- **Signal Orange** (#C8481A): the "= key". Fills the single primary action on each screen (Add to Cart, Sign In, Place Order, Subscribe) and the tuning-scale needle. White text on it reaches 4.7:1. **Signal Orange Deep** (#B03D13) is its hover state and the colour of the price readout text.

### Secondary
- **Status Green** (#3E8E5A): the power LED. Used only as a dot meaning in stock, signed in, or service live. **Status Green Text** (#2B6A41) is used where green must be read as text (discounts, success messages).

### Neutral
- **Charcoal Body** (#1F1F1E): header and footer bands, primary ink, dark keys, toasts.
- **Graphite** (#2B2A28) / **Graphite Soft** (#3D3C39): drawing ink and secondary text.
- **Slate Text** (#5E5C57): muted text: captions, categories, labels.
- **Appliance Grey** (#E2E2E0): page ground and product plates.
- **Plastic Mid** (#D3D3CF): hero and quick-view plates, switch tracks.
- **Aluminium** (#F5F5F3) / **Aluminium Sunk** (#ECECEA): panels, entries, key caps, table headers.
- **Rule** (#CACAC5) / **Rule Strong** (#BEBAB1): hairlines and input borders.
- **Alarm Red** (#B3261E): errors and destructive actions only. Alerts use paired tints: success (#DDEBDF / #A9CDB2 / #1F4A2D) and error (#F5DEDB / #E4ADA7 / #7A1A14).
- **White** (#FFFFFF): input fields and text on the orange key. **Black** (#000000): only as the header's bottom hairline and in shadow alphas.

### Named Rules
**The One Key Rule.** Each screen has exactly one orange action family. Secondary actions are aluminium keys or the charcoal key, never a second orange.

**The Indicator Rule.** Green is a dot, never a field. It states that something is on; it never decorates.

## Typography

**Display Font:** Schibsted Grotesk (with Helvetica Neue, Arial)
**Body Font:** Hanken Grotesk (with Helvetica Neue, Arial)

**Character:** a neo-grotesk pair, catalogue-plain. Schibsted carries headings with tight negative tracking. Hanken carries the interface and all data, with tabular figures where numbers are compared.

### Hierarchy
- **Display** (800, clamp(2.6rem, 5.4vw, 4.75rem), 0.98): the home hero only.
- **Headline** (700, 3rem, -0.035em): page titles (Product Catalog, Shopping Cart).
- **Title** (700, 1.375–1.75rem): section and panel headings, product names in the spec card.
- **Body** (400, 1rem, 1.55): running text, kept to 34–52ch.
- **Label** (600, 0.875rem): form labels, keys, nav.
- **Data** (600, 0.875rem, tabular figures): spec tables, cart columns, totals.

### Named Rules
**The Fixed Ramp Rule.** Hierarchy moves only in steps of the size ramp (12/14/16/18/22/28/36/48/hero). Emphasis is a size or weight step, never a new colour.

## Layout

- Container max 1240px, gutter 16px on phones and 32px from 768px.
- Spacing runs on a 4pt scale (4–96px). Sections are separated by 96px (64px on phones).
- The home hero is a 5/12 + 7/12 split. On phones the product card leads, so Add to Cart sits in the first viewport.
- The catalogue is a 280px sticky filter panel plus a ruled product grid using auto-fill minmax(250px, 1fr). It drops to 2 columns on phones and 1 column below 400px.
- The cart and checkout are a form column plus a 380px summary panel, which goes static and stacks below 1080px.
- Breakpoints: 400, 640, 767/768, 860, 1080px.

## Elevation & Depth

Two depths only. Panels (filters, cart, checkout sections, auth card) lift with a soft ambient shadow. Keys carry a moulded-plastic shadow (1px offset plus soft blur) that collapses when pressed. Inside a panel, structure comes from hairline rules, not further elevation.

### Named Rules
**The No Glow Rule.** Shadows always carry offset and blur. No zero-offset coloured halos.

## Shapes

Small, appliance-like radii: 6px keys and inputs, 4px panels, 3px plates, fully round only for badges, status dots and round icon keys. Product grids use 1px gaps on the rule colour, so entries read as one ruled sheet.

## Components

- **Keys (buttons):** 44px minimum height (52px large, 40px small, 32px extra-small). Aluminium by default, orange for primary, charcoal for strong secondary. Hover lightens to white; press moves 2px down and drops the shadow.
- **Header band:** charcoal, 64px, sticky. The wordmark is a ring with an orange centre dot. The active nav link carries an orange dot. The cart is an aluminium key with a charcoal count badge.
- **Product entry:** a grey plate with the drawing, a model number (NS-xx) bottom-right and a badge top-left. Below it: category and rating, title, price with struck old price, a stock indicator, and an orange Add to Cart with a square quick-view key.
- **Spec table:** label/value rows with hairline rules and tabular values.
- **Tuning scale (price filter):** a charcoal inset well with minor and major tick marks, numerals 20–1000, and a 4px orange needle as the range thumb.
- **Two-position switch (auth tabs):** a recessed plastic track; the selected side is an aluminium key.
- **Order slip (receipt):** a panel headed "Order slip" with dashed row rules and a display-size total.
- **Toasts:** charcoal slips, bottom-right, with a drawn icon tinted by type.

## Do's and Don'ts

**Do**
- Draw icons from the sprite in `app.js` (24px grid, 1.6px stroke, round joins).
- Keep every `data-testid`, `id`, `name` and JS state class (`d-none`, `active`, `alert-*`, `feedback-msg success|error`, `toast-*`) intact. The test suite locates by them.
- Use tabular figures for numbers that are compared in tables and columns.

**Don't**
- Don't add a second orange action to a screen.
- Don't use emoji or Unicode glyphs as icons.
- Don't put a kicker or eyebrow label above a heading.
- Don't box product entries as floating cards; use the ruled grid.
- Don't add coloured glows or gradient text.
