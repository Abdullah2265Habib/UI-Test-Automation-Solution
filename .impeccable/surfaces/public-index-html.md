---
version: 1
slug: "public-index-html"
primary_target: "public/index.html"
related_targets: ["public/products.html","public/cart.html","public/checkout.html","public/login.html","public/contact.html"]
---

## Scope

Whole NovaStore storefront redesign (replacement world). Home is Persuade; catalog, auth, cart, checkout and contact are Operate and take only type, palette, density and the signature move from the world.

Audience: shoppers of premium everyday tech/apparel/home/fitness goods (presentation); QA engineers driving Playwright (operators). Constraint: every data-testid, id, name and JS state class is preserved.

## Direction contract

THESIS: NovaStore is a 1960s–70s industrial-design product catalogue you can order from. Each product is a measured object on grey plastic with a spec table, never a promo card. It refuses the white card grid with a blue CTA, and the dark-luxury gold store.

OWN-WORLD: warm appliance-grey ground (#E7E5E0), off-white aluminium panels (#F6F5F2), charcoal body (#1F1F1E) for header and footer bands. Exactly one signal orange (#E5591E, the "= key") marks the primary action on every screen. A green status dot (#3E8E5A) means on / in stock. Grotesk type (Schibsted Grotesk display, Hanken Grotesk text) with tabular figures. Key-cap buttons, hairline spec tables, speaker-grille dot fields, and authored SVG product drawings in the same palette.

STORY: the visitor sees a real object with its price and specs, understands it is a curated design store, and adds it to cart from the first viewport. They then browse a catalogue they can filter like tuning a radio, and order through a calm order form.

FIRST VIEWPORT: charcoal header band with wordmark, nav and cart key. Left 5/12: "Catalogue 26" heading at display scale, one-line offer, orange Add to Cart plus a grey "Browse catalogue" key. Right 7/12: the AeroSound object drawn large on a grey plate with a speaker-grille field, a model number, and a spec table (price, battery, rating, stock dot). Below the fold: a ruled contents strip of the four departments.

FORM: industrial-design product catalogue. My #1 grounded candidate, chosen by the user as IMPECCABLE'S PICK. seed:ee3e5d8ceac53046. Signature interaction: the catalogue price filter is a radio tuning scale (ticks, numerals, orange needle). Motion grammar: a single physical "key press" (2px travel, soft shadow collapse) on every key, plus one staged load of the hero object.

FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance

## Unresolved

- No real product photography exists; products are authored SVG drawings (synthetic).
