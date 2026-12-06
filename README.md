# The Brew Moon Cafe

A website for The Brew Moon Cafe — an all-day kitchen and coffee bar at
7th Main Road, 6th Cross, NRI Layout, Bengaluru 560016.

**Live site:** <https://aryan-bot101.github.io/brew-moon-cafe/>

## About the build

Two hand-written pages, no framework and no build step on the server:

| | |
|---|---|
| `index.html` | Landing page — hero, kitchen, dish carousel, bean story, reviews, the room, find us. No prices. |
| `menu.html` | The full menu with prices, in nine categories, with a sticky filter bar. |
| `css/app.css` | One stylesheet. CSS custom properties, Flexbox and Grid. |
| `js/app.js` | Vanilla JavaScript — no libraries. |
| `img/` | The cafe's own photographs. |
| `_build.py` | Generates the two HTML pages from shared templates so the markup can't drift apart. |

### Techniques used

- Semantic HTML5 with landmark elements and ARIA labels
- CSS custom properties, Flexbox, CSS Grid, scroll-snap, `mix-blend-mode`
- Responsive from 360px to desktop, with a mobile breakpoint at 860px
- `IntersectionObserver` scroll reveals
- A live open/closed indicator computed against the real opening hours in `Asia/Kolkata`
- A scroll-driven moon that crosses the foot of the page, changing phase as it goes
- Drag-to-scroll dish carousel built on pointer events
- Scroll-spy on the menu filters
- `prefers-reduced-motion` honoured throughout

### Running it locally

```
python3 -m http.server 8000
```

Then open <http://localhost:8000>.

To regenerate the two HTML pages after editing `_build.py`:

```
python3 _build.py
```

## Credits

Photographs of the cafe, its rooms and its food are the business's own. The
coffee-estate and a few dish images are royalty-free stock from Unsplash.
