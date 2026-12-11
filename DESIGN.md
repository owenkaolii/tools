# Design brief for the store tools

Paste this into any session that builds or changes a tool.

## Who and where
- Users: Jotun dealer staff in Batam and other dealers. Phone, one hand, in a busy shop.
- Owner (Owen) is dyslexic. Readability beats style.
- Jobs: quote a colour price fast, look up a list price, calculate paint needed.

## Look comes from the shop, not from a style
- Real material: colour codes ("4226 Thunder Hero"), pack sizes (20L, 2.5L, 0.9L), bases (A, B, C, AA, Yellow), Rupiah prices (Rp 3.728.876), Jotun price-list rows.
- Structure like a printed price list: rows and lines, code on the left, price on the right.
- The price is the biggest thing on each row.
- One memorable thing per tool. Generator: the real paint colour as a swatch (planned). Everything else stays quiet.

## Colours
- Background #EFEDE3: close to Jotun 1001 Egg White (hex from third-party sites, not official). Warm white helps dyslexic reading.
- Surface #FFFFFF. Text #1A1814. Secondary text #5E5A52 (passes 4.5:1). Lines #C8C3B8.
- Header #1A1814. Base tag #2A4A7A outline.
- No gradients, glow, shadows or decorative accent colours. Paint colours are the only colour.

## Type
- One font: the phone's own (system-ui, Roboto, Arial). No web fonts.
- Body 14-16px, product names 16px, prices 18px bold. Nothing below 12px.
- Sentence case. No ALL-CAPS labels, no letter-spacing, no italics.

## Shapes and controls
- Corners 4px or square. No pills, no card-in-card.
- Toggles only for real on/off choices, big enough for a thumb.
- No animation except tap feedback.

## Words
- Indonesian staff words: Kode warna, Kategori, Produk, Diskon, Salin ke WhatsApp.
- 1-2 word labels. No emoji, no taglines about the tool itself.

## Banned (AI defaults)
Space Grotesk, DM Sans, Inter, cream #F4F1EA-type backgrounds without a reason, purple/indigo, gradients, rounded card grids, pill badges, eyebrow labels, "A · B · C" strings, arrows on every button, emoji icons.

## Process
1. Plan first: palette, type, rough layout. Then check against the banned list. Then build.
2. Ask for several different directions and drop the most "default" one.
3. Test at phone width (390px) and on the cheapest staff phone, in shop light.

## Backups
- pricelistgenerator_classic.html, areacalculator_classic.html: designs before Dec 2026 (frozen; prices not updated).
