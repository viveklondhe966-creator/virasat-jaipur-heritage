# Round-I Submission Kit & Round-II Viva Guide

> Fill in your personal details below, review and customize the notes so they accurately describe your own verification and edits, then export this document to PDF before submitting.

## 1. Student Details
- **Name:** *(Your Full Name)*
- **Class / Year:** *(e.g. SY / TY B.Sc. Computer Science)*
- **Roll Number:** *(Your Roll No.)*
- **Contact:** *(Email / Phone)*
- **Selected Topic:** No. 2 — Tourism and Local Heritage (*Virasat: Jaipur Heritage*)
- **GitHub Repository:** `https://github.com/viveklondhe966-creator/virasat-jaipur-heritage`
- **Live Website URL:** *(Paste deployed GitHub Pages / Netlify / Vercel URL)*

---

## 2. Prompt Engineering Log (Section 4 & 6)

| Step | Prompt Summary | Purpose | What I Verified / Changed |
|---|---|---|---|
| **1. Initial Prompt** | *"From this PDF I want to make the website of tourism and local heritage — make the frontend and working interactive backend, make it attractive and cool with realistic images."* | Generate full-stack architecture matching Topic 2 scope (attractions, history, guides, gallery, interactive itinerary, visitor info). | Reviewed all 6 topic areas; verified responsive layout, editorial color palette, and local SQLite schema in `server.py`. |
| **2. Live Verification** | *"It's showing '127.0.0.1 refused to connect'."* | Start local Python server outside sandbox and run browser QA checks across every section. | Caught and fixed `₹undefined` price labels in the booking dropdown (`indian_rate`/`foreign_rate`) and tightened hero spacing so stats fit above the fold on `1280×673`. |
| **3. Media Quality Check** | Visual audit of downloaded heritage photographs. | Ensure all 11 photographs are crisp, authentic, non-duplicated Jaipur/Indian images stored locally. | Replaced generic/duplicate images with authentic Amber Fort, Hawa Mahal, Peacock Gate, Jantar Mantar, Panna Meena Stepwell, Jal Mahal, Nahargarh sunset, Albert Hall, Bapu Bazaar, block printing, and Rajasthani thali photos. |
| **4. Requirements Audit** | *"Does this contain my project requirements, idea, and concepts?"* | Cross-check finished project against all 4 pages of the college challenge PDF. | Discovered static hosts (GitHub Pages/Netlify/Vercel) don't run Python/SQLite; added dual-mode `api-adapter.js` + `data/seed.json` + relative asset paths so the site runs interactively everywhere. |
| **5. GitHub & Deploy** | *"viveklondhe966-creator this my github url can you upload it for me"* | Prepare clean Git repository, meaningful commits, README, deploy configs (`deploy-pages.yml`, `netlify.toml`, `vercel.json`), and submission checklist. | Reviewed `.gitignore` to exclude temporary files and `data/*.db`, added live deployment instructions. |

---

## 3. AI Tools Used & AI-Use Declaration
- **AI Tools Used:** Google Antigravity (Gemini) for brainstorming layout structure, drafting HTML/CSS/JS/Python code, debugging API/UI issues, and preparing documentation; Wikimedia Commons for openly licensed heritage photographs.
- **Declaration:** *I acknowledge using the AI assistant listed above to assist with initial drafting, debugging, and structuring this project. I have reviewed, tested, and verified the code, visual assets, and database/storage flows, and I understand how to explain and modify the website during the Round II live technical viva. (Add any personal edits you made here.)*

---

## 4. Round-II Technical Viva Quick Cheat Sheet
Be ready to demonstrate these quick live changes if judges ask:
1. **Change Theme Color:** Open `public/css/styles.css` → edit `:root` variables at the top (`--terracotta: #b84a39;`, `--indigo: #1f3a52;`, `--brass: #c68b2c;`).
2. **Add a New Attraction / Card:** Add an object to `ATTRACTIONS` in `seed_data.py` (for Python/SQLite mode) and `public/data/seed.json` (for GitHub Pages/Netlify/Vercel static mode).
3. **Explain the Dual-Mode Backend:** Open `public/js/api-adapter.js` — explain how `detectMode()` checks `api/health` and automatically falls back to `data/seed.json` + `localStorage` on static hosts.
4. **Explain Itinerary Route Map:** Open `renderHeritageMap()` in `public/js/app.js` — explain how each stop's `(map_x, map_y)` coordinates render SVG pins and connect the active day with a `<polyline>`.
5. **Show Database Records Live:** Click **Live API** (local) or **Demo DB** (deployed) in the top header to display the inspector drawer with live table/store counts.
