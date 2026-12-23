# Virasat — Jaipur Tourism & Local Heritage Platform

An editorial full-stack **Tourism and Local Heritage** web application built for **Topic 2** of the *AI-Powered Web Design & Prompt Engineering Challenge 2026–27* (Department of Computer Science).

- **GitHub Repository:** `https://github.com/viveklondhe966-creator/virasat-jaipur-heritage`
- **Live Demo (GitHub Pages / Netlify / Vercel):** *Paste your deployed URL here after enabling hosting*

## Dual-Mode Architecture
- **Local Full-Stack Mode:** Runs **Python 3.11 + SQLite3** (`server.py`, zero external dependencies!) with 9 relational tables.
- **Free Static Hosting Mode (GitHub Pages / Netlify / Vercel):** `public/js/api-adapter.js` automatically detects static hosting and switches to `public/data/seed.json` + browser `localStorage`, keeping 100% of interactive features working online!

## Features Mapped to Approved Scope
1. **Local Attractions** — Filterable, searchable catalog of 11 iconic Jaipur landmarks with era tags, entry fees, timings, accessibility, audio narration (Web Speech API), bookmarks, and **live visitor reviews** (post & delete).
2. **Cultural History** — Alternating editorial timeline tracing Jaipur from 1592 CE (Amber Fort) through 1727 urban planning, Jantar Mantar astronomy, Hawa Mahal, Albert Hall, and 2019 UNESCO World Heritage recognition.
3. **Travel Guides** — Magazine-style field guides (48-hour blueprint, golden-hour photography, living craft guilds, culinary notes) with a full article reader modal.
4. **Photo Gallery** — Asymmetric masonry gallery of authentic Wikimedia Commons photographs with category filtering, persistent **likes**, and a full-screen keyboard-navigable lightbox (`←` / `→` / `Esc`) with EXIF details.
5. **Interactive Itinerary Builder & Heritage Map** — Full CRUD itinerary studio:
   - Smart Auto-Build generator (choose duration, pace, and interests)
   - Add, reorder, move across days/slots, or delete stops
   - Interactive stylized Jaipur SVG map tracing each day’s route sequence with clickable pins
   - Live time, distance, and INR entry-cost summaries + printable layout
6. **Visitor Information & Pass Booking** — Live seasonal advisory, complete timings/fees matrix, local transit guide, emergency contacts, FAQs, **instant Composite Pass & Guided Walk booking** with unique `VIR-XXXXX` confirmation code and printable QR-style Digital Heritage Pass, booking lookup & cancellation, **helpdesk inquiry form**, and **newsletter dispatch signup**.
7. **Live Database Inspector** — Click **Live API** (local SQLite) or **Demo DB** (static host) in the header to inspect live record counts, recent bookings, reviews, inquiries, and subscribers.

## How to Run Locally (Python + SQLite)
```bash
python server.py
```
Or double-click **`start.bat`** on Windows, then visit **http://127.0.0.1:5050**.

## Deploy to Free Hosting
- **GitHub Pages:** Go to **Settings → Pages → Source → GitHub Actions**. `.github/workflows/deploy-pages.yml` automatically publishes `./public`.
- **Netlify / Vercel:** Connect the repository — `netlify.toml` and `vercel.json` already configure `public` as the publish directory.

## Key API Endpoints
- `GET /api/health` — Live DB status & table row counts
- `GET /api/attractions` / `GET /api/attractions/:id`
- `POST /api/attractions/:id/reviews` / `DELETE /api/reviews/:id`
- `POST /api/attractions/:id/bookmark`
- `GET /api/history`
- `GET /api/guides`
- `GET /api/gallery` / `POST /api/gallery/:id/like`
- `GET/POST /api/itineraries` / `POST /api/itineraries/auto-build`
- `POST/PATCH/DELETE /api/itineraries/:id/items[/:itemId]`
- `GET/POST/DELETE /api/bookings`
- `GET /api/visitor-info`
- `POST /api/inquiries`
- `POST /api/newsletter`
