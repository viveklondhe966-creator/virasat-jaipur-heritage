"""
Virasat — Tourism & Local Heritage Full-Stack Server
Zero-dependency Python 3.11 + SQLite REST API and static frontend host.
Run: python server.py
"""

from __future__ import annotations

import json
import mimetypes
import os
import random
import re
import sqlite3
import string
import sys
import traceback
from datetime import datetime
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlparse

from seed_data import (
    ATTRACTIONS,
    DEFAULT_ITINERARY,
    GALLERY_PHOTOS,
    HISTORY_TIMELINE,
    SEED_REVIEWS,
    TRAVEL_GUIDES,
    VISITOR_INFO,
)

BASE_DIR = Path(__file__).resolve().parent
PUBLIC_DIR = BASE_DIR / "public"
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "heritage.db"

PASS_TYPES = {
    "composite": {
        "label": "2-Day Composite Heritage Pass",
        "indian_rate": 300,
        "foreign_rate": 1000,
    },
    "dawn-walk": {
        "label": "Dawn Architecture & Hawa Mahal Walk",
        "indian_rate": 550,
        "foreign_rate": 1100,
    },
    "craft-studio": {
        "label": "Sanganer Block Print Workshop",
        "indian_rate": 750,
        "foreign_rate": 1350,
    },
    "culinary-trail": {
        "label": "Royal Old City Culinary Trail",
        "indian_rate": 850,
        "foreign_rate": 1450,
    },
    "sunset-fort": {
        "label": "Amber & Nahargarh Sunset Tour",
        "indian_rate": 950,
        "foreign_rate": 1750,
    },
}


def now_iso() -> str:
    return datetime.utcnow().replace(microsecond=0).isoformat() + "Z"


def gen_code(prefix: str = "VIR") -> str:
    chars = "".join(random.choices(string.ascii_uppercase + string.digits, k=5))
    return f"{prefix}-{chars}"


def get_conn() -> sqlite3.Connection:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(DB_PATH), check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def init_db() -> None:
    conn = get_conn()
    cur = conn.cursor()

    cur.executescript(
        """
        CREATE TABLE IF NOT EXISTS attractions (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            local_name TEXT,
            category TEXT NOT NULL,
            era TEXT,
            district TEXT,
            short_desc TEXT,
            full_desc TEXT,
            highlights_json TEXT,
            timings TEXT,
            duration_hours REAL DEFAULT 1.5,
            fee_indian INTEGER DEFAULT 0,
            fee_foreign INTEGER DEFAULT 0,
            best_time TEXT,
            best_season TEXT,
            crowd_level TEXT,
            accessibility TEXT,
            lat REAL,
            lng REAL,
            map_x REAL,
            map_y REAL,
            image_url TEXT,
            photographer TEXT,
            tags_json TEXT,
            featured INTEGER DEFAULT 0,
            audio_story TEXT,
            etiquette_tip TEXT,
            bookmarks INTEGER DEFAULT 0
        );

        CREATE TABLE IF NOT EXISTS history_timeline (
            id TEXT PRIMARY KEY,
            year TEXT NOT NULL,
            title TEXT NOT NULL,
            subtitle TEXT,
            summary TEXT,
            key_fact TEXT,
            image_url TEXT,
            landmark_id TEXT
        );

        CREATE TABLE IF NOT EXISTS travel_guides (
            id TEXT PRIMARY KEY,
            category TEXT,
            title TEXT NOT NULL,
            subtitle TEXT,
            read_time TEXT,
            author TEXT,
            published TEXT,
            image_url TEXT,
            summary TEXT,
            sections_json TEXT,
            tips_json TEXT
        );

        CREATE TABLE IF NOT EXISTS gallery_photos (
            id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            location TEXT,
            category TEXT,
            caption TEXT,
            image_url TEXT,
            photographer TEXT,
            camera TEXT,
            attraction_id TEXT,
            likes INTEGER DEFAULT 0,
            aspect TEXT DEFAULT 'square'
        );

        CREATE TABLE IF NOT EXISTS reviews (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            attraction_id TEXT NOT NULL,
            visitor_name TEXT NOT NULL,
            visitor_origin TEXT DEFAULT 'Traveller',
            rating INTEGER NOT NULL CHECK(rating >= 1 AND rating <= 5),
            comment TEXT NOT NULL,
            created_at TEXT NOT NULL,
            FOREIGN KEY (attraction_id) REFERENCES attractions(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS itineraries (
            id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            traveler_style TEXT,
            days INTEGER NOT NULL DEFAULT 3,
            share_code TEXT UNIQUE,
            notes TEXT,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS itinerary_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            itinerary_id TEXT NOT NULL,
            attraction_id TEXT NOT NULL,
            day INTEGER NOT NULL DEFAULT 1,
            slot TEXT NOT NULL DEFAULT 'Morning',
            sort_order INTEGER NOT NULL DEFAULT 1,
            note TEXT DEFAULT '',
            FOREIGN KEY (itinerary_id) REFERENCES itineraries(id) ON DELETE CASCADE,
            FOREIGN KEY (attraction_id) REFERENCES attractions(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            booking_code TEXT UNIQUE NOT NULL,
            pass_type TEXT NOT NULL,
            pass_label TEXT NOT NULL,
            visitor_name TEXT NOT NULL,
            visitor_email TEXT NOT NULL,
            visitor_phone TEXT,
            visitor_category TEXT NOT NULL DEFAULT 'indian',
            visit_date TEXT NOT NULL,
            guests INTEGER NOT NULL DEFAULT 1,
            is_student INTEGER NOT NULL DEFAULT 0,
            total_inr INTEGER NOT NULL DEFAULT 0,
            special_notes TEXT DEFAULT '',
            status TEXT NOT NULL DEFAULT 'Confirmed',
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS inquiries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            topic TEXT NOT NULL,
            message TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Received',
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS newsletter_subscribers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            created_at TEXT NOT NULL
        );
        """
    )

    # Seed attractions if empty
    existing = cur.execute("SELECT COUNT(*) FROM attractions").fetchone()[0]
    if existing == 0:
        for a in ATTRACTIONS:
            cur.execute(
                """
                INSERT INTO attractions (
                    id, name, local_name, category, era, district, short_desc, full_desc,
                    highlights_json, timings, duration_hours, fee_indian, fee_foreign,
                    best_time, best_season, crowd_level, accessibility, lat, lng,
                    map_x, map_y, image_url, photographer, tags_json, featured,
                    audio_story, etiquette_tip, bookmarks
                ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
                """,
                (
                    a["id"], a["name"], a["local_name"], a["category"], a["era"],
                    a["district"], a["short_desc"], a["full_desc"],
                    json.dumps(a["highlights"]), a["timings"], a["duration_hours"],
                    a["fee_indian"], a["fee_foreign"], a["best_time"], a["best_season"],
                    a["crowd_level"], a["accessibility"], a["lat"], a["lng"],
                    a["map_x"], a["map_y"], a["image_url"], a["photographer"],
                    json.dumps(a["tags"]), a["featured"], a["audio_story"],
                    a["etiquette_tip"], random.randint(28, 165),
                ),
            )

    if cur.execute("SELECT COUNT(*) FROM history_timeline").fetchone()[0] == 0:
        for h in HISTORY_TIMELINE:
            cur.execute(
                "INSERT INTO history_timeline VALUES (?,?,?,?,?,?,?,?)",
                (h["id"], h["year"], h["title"], h["subtitle"], h["summary"],
                 h["key_fact"], h["image_url"], h["landmark_id"]),
            )

    if cur.execute("SELECT COUNT(*) FROM travel_guides").fetchone()[0] == 0:
        for g in TRAVEL_GUIDES:
            cur.execute(
                "INSERT INTO travel_guides VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                (g["id"], g["category"], g["title"], g["subtitle"], g["read_time"],
                 g["author"], g["published"], g["image_url"], g["summary"],
                 json.dumps(g["sections"]), json.dumps(g["tips"])),
            )

    if cur.execute("SELECT COUNT(*) FROM gallery_photos").fetchone()[0] == 0:
        for p in GALLERY_PHOTOS:
            cur.execute(
                "INSERT INTO gallery_photos VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                (p["id"], p["title"], p["location"], p["category"], p["caption"],
                 p["image_url"], p["photographer"], p["camera"], p["attraction_id"],
                 p["likes"], p["aspect"]),
            )

    if cur.execute("SELECT COUNT(*) FROM reviews").fetchone()[0] == 0:
        ts = now_iso()
        for aid, name, origin, rating, comment in SEED_REVIEWS:
            cur.execute(
                """
                INSERT INTO reviews (attraction_id, visitor_name, visitor_origin, rating, comment, created_at)
                VALUES (?,?,?,?,?,?)
                """,
                (aid, name, origin, rating, comment, ts),
            )

    if cur.execute("SELECT COUNT(*) FROM itineraries").fetchone()[0] == 0:
        ts = now_iso()
        d = DEFAULT_ITINERARY
        cur.execute(
            """
            INSERT INTO itineraries (id, title, traveler_style, days, share_code, notes, created_at, updated_at)
            VALUES (?,?,?,?,?,?,?,?)
            """,
            (d["id"], d["title"], d["traveler_style"], d["days"], d["share_code"], d["notes"], ts, ts),
        )
        for item in d["items"]:
            cur.execute(
                """
                INSERT INTO itinerary_items (itinerary_id, attraction_id, day, slot, sort_order, note)
                VALUES (?,?,?,?,?,?)
                """,
                (d["id"], item["attraction_id"], item["day"], item["slot"], item["sort_order"], item["note"]),
            )

    if cur.execute("SELECT COUNT(*) FROM bookings").fetchone()[0] == 0:
        cur.execute(
            """
            INSERT INTO bookings (
                booking_code, pass_type, pass_label, visitor_name, visitor_email, visitor_phone,
                visitor_category, visit_date, guests, is_student, total_inr, special_notes, status, created_at
            ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)
            """,
            (
                "VIR-DEMO1", "composite", PASS_TYPES["composite"]["label"],
                "Aditi Malhotra", "aditi@example.com", "+91 98200 11223",
                "indian", "2026-12-28", 2, 0, 600, "Sunrise entry preferred at Amber Fort.",
                "Confirmed", now_iso(),
            ),
        )

    conn.commit()
    conn.close()


def serialize_attraction(row: sqlite3.Row, conn: sqlite3.Connection, include_reviews: bool = False) -> dict:
    stats = conn.execute(
        "SELECT COUNT(*) AS cnt, ROUND(AVG(rating), 2) AS avg_rating FROM reviews WHERE attraction_id = ?",
        (row["id"],),
    ).fetchone()
    data = {
        "id": row["id"],
        "name": row["name"],
        "local_name": row["local_name"],
        "category": row["category"],
        "era": row["era"],
        "district": row["district"],
        "short_desc": row["short_desc"],
        "full_desc": row["full_desc"],
        "highlights": json.loads(row["highlights_json"] or "[]"),
        "timings": row["timings"],
        "duration_hours": row["duration_hours"],
        "fee_indian": row["fee_indian"],
        "fee_foreign": row["fee_foreign"],
        "best_time": row["best_time"],
        "best_season": row["best_season"],
        "crowd_level": row["crowd_level"],
        "accessibility": row["accessibility"],
        "lat": row["lat"],
        "lng": row["lng"],
        "map_x": row["map_x"],
        "map_y": row["map_y"],
        "image_url": row["image_url"],
        "photographer": row["photographer"],
        "tags": json.loads(row["tags_json"] or "[]"),
        "featured": bool(row["featured"]),
        "audio_story": row["audio_story"],
        "etiquette_tip": row["etiquette_tip"],
        "bookmarks": row["bookmarks"],
        "review_count": stats["cnt"] or 0,
        "rating": float(stats["avg_rating"]) if stats["avg_rating"] is not None else 4.8,
    }
    if include_reviews:
        revs = conn.execute(
            """
            SELECT id, visitor_name, visitor_origin, rating, comment, created_at
            FROM reviews WHERE attraction_id = ? ORDER BY id DESC
            """,
            (row["id"],),
        ).fetchall()
        data["reviews"] = [dict(r) for r in revs]
        photos = conn.execute(
            "SELECT * FROM gallery_photos WHERE attraction_id = ?", (row["id"],)
        ).fetchall()
        data["photos"] = [dict(p) for p in photos]
    return data


def serialize_itinerary(row: sqlite3.Row, conn: sqlite3.Connection) -> dict:
    items = conn.execute(
        """
        SELECT i.id, i.itinerary_id, i.attraction_id, i.day, i.slot, i.sort_order, i.note,
               a.name, a.local_name, a.category, a.district, a.duration_hours,
               a.fee_indian, a.fee_foreign, a.image_url, a.best_time,
               a.map_x, a.map_y, a.lat, a.lng, a.timings
        FROM itinerary_items i
        JOIN attractions a ON a.id = i.attraction_id
        WHERE i.itinerary_id = ?
        ORDER BY i.day ASC,
                 CASE i.slot WHEN 'Morning' THEN 1 WHEN 'Afternoon' THEN 2 WHEN 'Evening' THEN 3 ELSE 4 END ASC,
                 i.sort_order ASC, i.id ASC
        """,
        (row["id"],),
    ).fetchall()

    item_list = [dict(x) for x in items]
    total_hours = round(sum(float(x["duration_hours"] or 0) for x in item_list), 1)
    total_indian = sum(int(x["fee_indian"] or 0) for x in item_list)
    total_foreign = sum(int(x["fee_foreign"] or 0) for x in item_list)

    # Rough distance estimate between consecutive plotted points
    est_km = 0.0
    prev = None
    for it in item_list:
        if prev and prev["day"] == it["day"]:
            dx = (it["map_x"] - prev["map_x"]) * 0.16
            dy = (it["map_y"] - prev["map_y"]) * 0.16
            est_km += (dx * dx + dy * dy) ** 0.5
        prev = it

    return {
        "id": row["id"],
        "title": row["title"],
        "traveler_style": row["traveler_style"],
        "days": row["days"],
        "share_code": row["share_code"],
        "notes": row["notes"],
        "created_at": row["created_at"],
        "updated_at": row["updated_at"],
        "items": item_list,
        "summary": {
            "stop_count": len(item_list),
            "total_hours": total_hours,
            "total_indian_inr": total_indian,
            "total_foreign_inr": total_foreign,
            "est_distance_km": round(est_km, 1),
        },
    }


def auto_build_itinerary(conn: sqlite3.Connection, payload: dict) -> dict:
    days = max(1, min(4, int(payload.get("days", 2))))
    pace = str(payload.get("pace", "balanced")).lower()
    interests = [str(x).lower() for x in payload.get("interests", [])]
    title = str(payload.get("title") or f"Custom {days}-Day Jaipur Trail").strip()[:80]

    per_day = {"relaxed": 2, "balanced": 3, "packed": 4}.get(pace, 3)
    target_count = days * per_day

    rows = conn.execute("SELECT * FROM attractions").fetchall()
    scored = []
    for r in rows:
        tags = [t.lower() for t in json.loads(r["tags_json"] or "[]")]
        cat = (r["category"] or "").lower()
        score = 2 if r["featured"] else 0
        for intr in interests:
            if intr in cat or any(intr in t for t in tags):
                score += 4
            if intr in (r["short_desc"] or "").lower():
                score += 1
        scored.append((score, random.random() * 0.5, r))

    scored.sort(key=lambda x: (x[0], x[1]), reverse=True)
    chosen = [x[2] for x in scored[: min(len(scored), target_count)]]

    # Group slots naturally by each attraction's best_time
    def preferred_slot(bt: str) -> str:
        low = (bt or "").lower()
        if "sunrise" in low or "early" in low or "morning" in low:
            return "Morning"
        if "evening" in low or "sunset" in low or "twilight" in low or "night" in low:
            return "Evening"
        return "Afternoon"

    itin_id = "itin-" + "".join(random.choices(string.ascii_lowercase + string.digits, k=8))
    share_code = gen_code("VIR")
    ts = now_iso()
    style_label = f"{pace.title()} · {', '.join(i.title() for i in interests[:3]) or 'All Highlights'}"

    conn.execute(
        """
        INSERT INTO itineraries (id, title, traveler_style, days, share_code, notes, created_at, updated_at)
        VALUES (?,?,?,?,?,?,?,?)
        """,
        (
            itin_id, title, style_label, days, share_code,
            f"Auto-curated {pace} heritage route matching your interests.", ts, ts,
        ),
    )

    slots_cycle = ["Morning", "Afternoon", "Evening"]
    for idx, attr in enumerate(chosen):
        day = (idx // per_day) + 1
        if day > days:
            day = days
        slot = preferred_slot(attr["best_time"]) if per_day <= 3 else slots_cycle[min(2, idx % per_day)]
        conn.execute(
            """
            INSERT INTO itinerary_items (itinerary_id, attraction_id, day, slot, sort_order, note)
            VALUES (?,?,?,?,?,?)
            """,
            (itin_id, attr["id"], day, slot, (idx % per_day) + 1, f"Best light: {attr['best_time']}."),
        )

    conn.commit()
    row = conn.execute("SELECT * FROM itineraries WHERE id = ?", (itin_id,)).fetchone()
    return serialize_itinerary(row, conn)


class HeritageHandler(BaseHTTPRequestHandler):
    server_version = "VirasatHeritage/1.0"

    def log_message(self, fmt: str, *args) -> None:
        # Clean concise console log
        print(f"[{datetime.now().strftime('%H:%M:%S')}] {self.command} {self.path} -> {args[1] if len(args) > 1 else ''}")

    def send_json(self, payload: dict | list, status: int = 200) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, PATCH, DELETE, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def read_json(self) -> dict:
        length = int(self.headers.get("Content-Length", 0))
        if length <= 0:
            return {}
        raw = self.rfile.read(length).decode("utf-8")
        return json.loads(raw) if raw.strip() else {}

    def do_OPTIONS(self) -> None:
        self.send_response(HTTPStatus.NO_CONTENT)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, PATCH, DELETE, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def serve_static(self, rel_path: str) -> None:
        if rel_path in ("", "/"):
            rel_path = "/index.html"
        safe_path = unquote(rel_path).lstrip("/")
        if ".." in Path(safe_path).parts:
            self.send_json({"error": "Forbidden"}, 403)
            return

        target = (PUBLIC_DIR / safe_path).resolve()
        if not str(target).startswith(str(PUBLIC_DIR.resolve())):
            self.send_json({"error": "Forbidden"}, 403)
            return
        if not target.exists() or target.is_dir():
            target = PUBLIC_DIR / "index.html"

        if not target.exists():
            self.send_json({"error": "Frontend files not found"}, 404)
            return

        mime, _ = mimetypes.guess_type(str(target))
        if str(target).endswith(".js"):
            mime = "application/javascript; charset=utf-8"
        elif str(target).endswith(".css"):
            mime = "text/css; charset=utf-8"
        elif str(target).endswith(".html"):
            mime = "text/html; charset=utf-8"
        elif str(target).endswith(".svg"):
            mime = "image/svg+xml"
        data = target.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", mime or "application/octet-stream")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-cache" if target.suffix in {".html", ".js", ".css"} else "public, max-age=86400")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path.rstrip("/") or "/"
        qs = parse_qs(parsed.query)

        if not path.startswith("/api"):
            self.serve_static(parsed.path)
            return

        conn = get_conn()
        try:
            if path == "/api/health":
                counts = {
                    table: conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
                    for table in (
                        "attractions", "history_timeline", "travel_guides",
                        "gallery_photos", "reviews", "itineraries", "bookings",
                        "inquiries", "newsletter_subscribers",
                    )
                }
                self.send_json({
                    "status": "ok",
                    "database": "SQLite3",
                    "db_path": "data/heritage.db",
                    "timestamp": now_iso(),
                    "counts": counts,
                })
                return

            if path == "/api/attractions":
                category = qs.get("category", [""])[0].strip()
                search = qs.get("search", [""])[0].strip().lower()
                featured = qs.get("featured", [""])[0].strip()
                sort = qs.get("sort", ["featured"])[0].strip()

                rows = conn.execute("SELECT * FROM attractions").fetchall()
                items = [serialize_attraction(r, conn) for r in rows]

                if category and category.lower() != "all":
                    items = [x for x in items if x["category"].lower() == category.lower()]
                if featured == "1":
                    items = [x for x in items if x["featured"]]
                if search:
                    items = [
                        x for x in items
                        if search in x["name"].lower()
                        or search in x["short_desc"].lower()
                        or search in x["district"].lower()
                        or search in x["category"].lower()
                        or any(search in t.lower() for t in x["tags"])
                    ]

                if sort == "rating":
                    items.sort(key=lambda x: (x["rating"], x["review_count"]), reverse=True)
                elif sort == "fee_low":
                    items.sort(key=lambda x: x["fee_indian"])
                elif sort == "duration":
                    items.sort(key=lambda x: x["duration_hours"])
                elif sort == "name":
                    items.sort(key=lambda x: x["name"])
                else:
                    items.sort(key=lambda x: (x["featured"], x["rating"], x["bookmarks"]), reverse=True)

                categories = sorted({r["category"] for r in rows})
                self.send_json({"attractions": items, "categories": categories, "total": len(items)})
                return

            m = re.fullmatch(r"/api/attractions/([a-z0-9-]+)", path)
            if m:
                row = conn.execute("SELECT * FROM attractions WHERE id = ?", (m.group(1),)).fetchone()
                if not row:
                    self.send_json({"error": "Attraction not found"}, 404)
                    return
                self.send_json(serialize_attraction(row, conn, include_reviews=True))
                return

            if path == "/api/history":
                rows = conn.execute("SELECT * FROM history_timeline ORDER BY year ASC").fetchall()
                self.send_json({"eras": [dict(r) for r in rows]})
                return

            if path == "/api/guides":
                rows = conn.execute("SELECT * FROM travel_guides").fetchall()
                guides = []
                for r in rows:
                    g = dict(r)
                    g["sections"] = json.loads(g.pop("sections_json") or "[]")
                    g["tips"] = json.loads(g.pop("tips_json") or "[]")
                    guides.append(g)
                self.send_json({"guides": guides})
                return

            if path == "/api/gallery":
                category = qs.get("category", [""])[0].strip()
                search = qs.get("search", [""])[0].strip().lower()
                rows = conn.execute("SELECT * FROM gallery_photos").fetchall()
                photos = [dict(r) for r in rows]
                categories = sorted({p["category"] for p in photos})
                if category and category.lower() != "all":
                    photos = [p for p in photos if p["category"].lower() == category.lower()]
                if search:
                    photos = [
                        p for p in photos
                        if search in p["title"].lower() or search in p["location"].lower() or search in p["caption"].lower()
                    ]
                self.send_json({"photos": photos, "categories": categories, "total": len(photos)})
                return

            if path == "/api/itineraries":
                rows = conn.execute("SELECT * FROM itineraries ORDER BY updated_at DESC").fetchall()
                self.send_json({"itineraries": [serialize_itinerary(r, conn) for r in rows]})
                return

            m = re.fullmatch(r"/api/itineraries/([a-zA-Z0-9-]+)", path)
            if m:
                row = conn.execute(
                    "SELECT * FROM itineraries WHERE id = ? OR UPPER(share_code) = UPPER(?)",
                    (m.group(1), m.group(1)),
                ).fetchone()
                if not row:
                    self.send_json({"error": "Itinerary not found"}, 404)
                    return
                self.send_json(serialize_itinerary(row, conn))
                return

            if path == "/api/bookings":
                code = qs.get("code", [""])[0].strip()
                if code:
                    rows = conn.execute(
                        "SELECT * FROM bookings WHERE UPPER(booking_code) = UPPER(?) ORDER BY id DESC",
                        (code,),
                    ).fetchall()
                else:
                    rows = conn.execute("SELECT * FROM bookings ORDER BY id DESC LIMIT 25").fetchall()
                self.send_json({"bookings": [dict(r) for r in rows], "pass_types": PASS_TYPES})
                return

            if path == "/api/visitor-info":
                fees = conn.execute(
                    "SELECT id, name, category, timings, fee_indian, fee_foreign, crowd_level, accessibility FROM attractions ORDER BY category, name"
                ).fetchall()
                self.send_json({
                    **VISITOR_INFO,
                    "pass_types": PASS_TYPES,
                    "fee_matrix": [dict(r) for r in fees],
                })
                return

            if path == "/api/admin/overview":
                recent_reviews = conn.execute(
                    """
                    SELECT r.id, r.visitor_name, r.rating, r.comment, r.created_at, a.name AS attraction_name
                    FROM reviews r JOIN attractions a ON a.id = r.attraction_id
                    ORDER BY r.id DESC LIMIT 10
                    """
                ).fetchall()
                recent_bookings = conn.execute(
                    "SELECT * FROM bookings ORDER BY id DESC LIMIT 10"
                ).fetchall()
                recent_inquiries = conn.execute(
                    "SELECT * FROM inquiries ORDER BY id DESC LIMIT 10"
                ).fetchall()
                subs = conn.execute(
                    "SELECT * FROM newsletter_subscribers ORDER BY id DESC LIMIT 10"
                ).fetchall()
                self.send_json({
                    "reviews": [dict(x) for x in recent_reviews],
                    "bookings": [dict(x) for x in recent_bookings],
                    "inquiries": [dict(x) for x in recent_inquiries],
                    "subscribers": [dict(x) for x in subs],
                })
                return

            self.send_json({"error": "Endpoint not found"}, 404)
        except Exception as exc:
            traceback.print_exc()
            self.send_json({"error": str(exc)}, 500)
        finally:
            conn.close()

    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path.rstrip("/")
        conn = get_conn()
        try:
            body = self.read_json()

            m = re.fullmatch(r"/api/attractions/([a-z0-9-]+)/bookmark", path)
            if m:
                aid = m.group(1)
                delta = 1 if body.get("active", True) else -1
                conn.execute(
                    "UPDATE attractions SET bookmarks = MAX(0, bookmarks + ?) WHERE id = ?",
                    (delta, aid),
                )
                conn.commit()
                row = conn.execute("SELECT bookmarks FROM attractions WHERE id = ?", (aid,)).fetchone()
                if not row:
                    self.send_json({"error": "Attraction not found"}, 404)
                    return
                self.send_json({"id": aid, "bookmarks": row["bookmarks"]})
                return

            m = re.fullmatch(r"/api/attractions/([a-z0-9-]+)/reviews", path)
            if m:
                aid = m.group(1)
                if not conn.execute("SELECT 1 FROM attractions WHERE id = ?", (aid,)).fetchone():
                    self.send_json({"error": "Attraction not found"}, 404)
                    return
                name = str(body.get("visitor_name", "")).strip()
                origin = str(body.get("visitor_origin", "Traveller")).strip() or "Traveller"
                comment = str(body.get("comment", "")).strip()
                try:
                    rating = int(body.get("rating", 5))
                except (ValueError, TypeError):
                    rating = 5
                rating = max(1, min(5, rating))

                if not name or not comment:
                    self.send_json({"error": "Name and review comment are required."}, 400)
                    return

                ts = now_iso()
                cur = conn.execute(
                    """
                    INSERT INTO reviews (attraction_id, visitor_name, visitor_origin, rating, comment, created_at)
                    VALUES (?,?,?,?,?,?)
                    """,
                    (aid, name[:80], origin[:60], rating, comment[:600], ts),
                )
                conn.commit()
                updated = serialize_attraction(
                    conn.execute("SELECT * FROM attractions WHERE id = ?", (aid,)).fetchone(),
                    conn,
                    include_reviews=True,
                )
                self.send_json({"created_id": cur.lastrowid, "attraction": updated}, 201)
                return

            m = re.fullmatch(r"/api/gallery/([a-z0-9-]+)/like", path)
            if m:
                pid = m.group(1)
                delta = 1 if body.get("liked", True) else -1
                conn.execute(
                    "UPDATE gallery_photos SET likes = MAX(0, likes + ?) WHERE id = ?",
                    (delta, pid),
                )
                conn.commit()
                row = conn.execute("SELECT likes FROM gallery_photos WHERE id = ?", (pid,)).fetchone()
                if not row:
                    self.send_json({"error": "Photo not found"}, 404)
                    return
                self.send_json({"id": pid, "likes": row["likes"]})
                return

            if path == "/api/itineraries/auto-build":
                itin = auto_build_itinerary(conn, body)
                self.send_json(itin, 201)
                return

            if path == "/api/itineraries":
                title = str(body.get("title", "")).strip() or "My Jaipur Heritage Plan"
                style = str(body.get("traveler_style", "Custom Exploration")).strip()
                days = max(1, min(7, int(body.get("days", 3))))
                notes = str(body.get("notes", "")).strip()
                itin_id = "itin-" + "".join(random.choices(string.ascii_lowercase + string.digits, k=8))
                ts = now_iso()
                conn.execute(
                    """
                    INSERT INTO itineraries (id, title, traveler_style, days, share_code, notes, created_at, updated_at)
                    VALUES (?,?,?,?,?,?,?,?)
                    """,
                    (itin_id, title[:80], style[:80], days, gen_code("VIR"), notes[:300], ts, ts),
                )
                conn.commit()
                row = conn.execute("SELECT * FROM itineraries WHERE id = ?", (itin_id,)).fetchone()
                self.send_json(serialize_itinerary(row, conn), 201)
                return

            m = re.fullmatch(r"/api/itineraries/([a-zA-Z0-9-]+)/items", path)
            if m:
                itin_id = m.group(1)
                aid = str(body.get("attraction_id", "")).strip()
                day = max(1, min(7, int(body.get("day", 1))))
                slot = str(body.get("slot", "Morning")).strip()
                if slot not in ("Morning", "Afternoon", "Evening"):
                    slot = "Morning"
                note = str(body.get("note", "")).strip()[:240]

                itin_row = conn.execute("SELECT * FROM itineraries WHERE id = ?", (itin_id,)).fetchone()
                if not itin_row:
                    self.send_json({"error": "Itinerary not found"}, 404)
                    return
                if not conn.execute("SELECT 1 FROM attractions WHERE id = ?", (aid,)).fetchone():
                    self.send_json({"error": "Attraction not found"}, 404)
                    return

                # Ensure itinerary days covers this day
                if day > itin_row["days"]:
                    conn.execute("UPDATE itineraries SET days = ? WHERE id = ?", (day, itin_id))

                next_order = conn.execute(
                    "SELECT COALESCE(MAX(sort_order), 0) + 1 FROM itinerary_items WHERE itinerary_id = ? AND day = ?",
                    (itin_id, day),
                ).fetchone()[0]
                conn.execute(
                    """
                    INSERT INTO itinerary_items (itinerary_id, attraction_id, day, slot, sort_order, note)
                    VALUES (?,?,?,?,?,?)
                    """,
                    (itin_id, aid, day, slot, next_order, note),
                )
                conn.execute("UPDATE itineraries SET updated_at = ? WHERE id = ?", (now_iso(), itin_id))
                conn.commit()
                row = conn.execute("SELECT * FROM itineraries WHERE id = ?", (itin_id,)).fetchone()
                self.send_json(serialize_itinerary(row, conn), 201)
                return

            if path == "/api/bookings":
                pass_type = str(body.get("pass_type", "composite")).strip()
                if pass_type not in PASS_TYPES:
                    self.send_json({"error": "Invalid pass type"}, 400)
                    return
                name = str(body.get("visitor_name", "")).strip()
                email = str(body.get("visitor_email", "")).strip()
                phone = str(body.get("visitor_phone", "")).strip()
                category = "foreign" if body.get("visitor_category") == "foreign" else "indian"
                visit_date = str(body.get("visit_date", "")).strip()
                guests = max(1, min(15, int(body.get("guests", 1))))
                is_student = 1 if body.get("is_student") else 0
                notes = str(body.get("special_notes", "")).strip()[:300]

                if not name or not email or not visit_date:
                    self.send_json({"error": "Full name, email, and visit date are required."}, 400)
                    return
                if "@" not in email:
                    self.send_json({"error": "Please enter a valid email address."}, 400)
                    return

                rate_key = "foreign_rate" if category == "foreign" else "indian_rate"
                unit = PASS_TYPES[pass_type][rate_key]
                total = unit * guests
                if is_student:
                    total = int(round(total * 0.5))

                code = gen_code("VIR")
                cur = conn.execute(
                    """
                    INSERT INTO bookings (
                        booking_code, pass_type, pass_label, visitor_name, visitor_email, visitor_phone,
                        visitor_category, visit_date, guests, is_student, total_inr, special_notes, status, created_at
                    ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)
                    """,
                    (
                        code, pass_type, PASS_TYPES[pass_type]["label"],
                        name[:90], email[:120], phone[:30], category, visit_date[:20],
                        guests, is_student, total, notes, "Confirmed", now_iso(),
                    ),
                )
                conn.commit()
                created = conn.execute("SELECT * FROM bookings WHERE id = ?", (cur.lastrowid,)).fetchone()
                self.send_json({"booking": dict(created)}, 201)
                return

            if path == "/api/inquiries":
                name = str(body.get("name", "")).strip()
                email = str(body.get("email", "")).strip()
                topic = str(body.get("topic", "General Visitor Info")).strip()
                message = str(body.get("message", "")).strip()
                if not name or not email or not message:
                    self.send_json({"error": "Name, email, and message are required."}, 400)
                    return
                cur = conn.execute(
                    "INSERT INTO inquiries (name, email, topic, message, status, created_at) VALUES (?,?,?,?,?,?)",
                    (name[:80], email[:120], topic[:80], message[:800], "Received", now_iso()),
                )
                conn.commit()
                self.send_json({"id": cur.lastrowid, "status": "Received", "message": "Thank you! Our heritage desk has logged your inquiry."}, 201)
                return

            if path == "/api/newsletter":
                email = str(body.get("email", "")).strip().lower()
                if not email or "@" not in email:
                    self.send_json({"error": "Please enter a valid email address."}, 400)
                    return
                conn.execute(
                    "INSERT OR IGNORE INTO newsletter_subscribers (email, created_at) VALUES (?,?)",
                    (email[:120], now_iso()),
                )
                conn.commit()
                self.send_json({"subscribed": True, "email": email}, 201)
                return

            self.send_json({"error": "Endpoint not found"}, 404)
        except Exception as exc:
            traceback.print_exc()
            self.send_json({"error": str(exc)}, 500)
        finally:
            conn.close()

    def do_PATCH(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path.rstrip("/")
        conn = get_conn()
        try:
            body = self.read_json()

            m = re.fullmatch(r"/api/itineraries/([a-zA-Z0-9-]+)/items/(\d+)", path)
            if m:
                itin_id, item_id = m.group(1), int(m.group(2))
                row = conn.execute(
                    "SELECT * FROM itinerary_items WHERE id = ? AND itinerary_id = ?",
                    (item_id, itin_id),
                ).fetchone()
                if not row:
                    self.send_json({"error": "Stop not found"}, 404)
                    return

                day = max(1, min(7, int(body.get("day", row["day"]))))
                slot = str(body.get("slot", row["slot"]))
                if slot not in ("Morning", "Afternoon", "Evening"):
                    slot = row["slot"]
                sort_order = int(body.get("sort_order", row["sort_order"]))
                note = str(body.get("note", row["note"]))[:240]

                conn.execute(
                    "UPDATE itinerary_items SET day = ?, slot = ?, sort_order = ?, note = ? WHERE id = ?",
                    (day, slot, sort_order, note, item_id),
                )
                conn.execute("UPDATE itineraries SET updated_at = ? WHERE id = ?", (now_iso(), itin_id))
                conn.commit()
                itin = conn.execute("SELECT * FROM itineraries WHERE id = ?", (itin_id,)).fetchone()
                self.send_json(serialize_itinerary(itin, conn))
                return

            m = re.fullmatch(r"/api/itineraries/([a-zA-Z0-9-]+)", path)
            if m:
                itin_id = m.group(1)
                row = conn.execute("SELECT * FROM itineraries WHERE id = ?", (itin_id,)).fetchone()
                if not row:
                    self.send_json({"error": "Itinerary not found"}, 404)
                    return
                title = str(body.get("title", row["title"])).strip()[:80]
                style = str(body.get("traveler_style", row["traveler_style"])).strip()[:80]
                days = max(1, min(7, int(body.get("days", row["days"]))))
                notes = str(body.get("notes", row["notes"])).strip()[:300]
                conn.execute(
                    "UPDATE itineraries SET title = ?, traveler_style = ?, days = ?, notes = ?, updated_at = ? WHERE id = ?",
                    (title, style, days, notes, now_iso(), itin_id),
                )
                conn.commit()
                updated = conn.execute("SELECT * FROM itineraries WHERE id = ?", (itin_id,)).fetchone()
                self.send_json(serialize_itinerary(updated, conn))
                return

            self.send_json({"error": "Endpoint not found"}, 404)
        except Exception as exc:
            traceback.print_exc()
            self.send_json({"error": str(exc)}, 500)
        finally:
            conn.close()

    def do_DELETE(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path.rstrip("/")
        conn = get_conn()
        try:
            m = re.fullmatch(r"/api/reviews/(\d+)", path)
            if m:
                conn.execute("DELETE FROM reviews WHERE id = ?", (int(m.group(1)),))
                conn.commit()
                self.send_json({"deleted": True})
                return

            m = re.fullmatch(r"/api/itineraries/([a-zA-Z0-9-]+)/items/(\d+)", path)
            if m:
                itin_id, item_id = m.group(1), int(m.group(2))
                conn.execute(
                    "DELETE FROM itinerary_items WHERE id = ? AND itinerary_id = ?",
                    (item_id, itin_id),
                )
                conn.execute("UPDATE itineraries SET updated_at = ? WHERE id = ?", (now_iso(), itin_id))
                conn.commit()
                row = conn.execute("SELECT * FROM itineraries WHERE id = ?", (itin_id,)).fetchone()
                if not row:
                    self.send_json({"error": "Itinerary not found"}, 404)
                    return
                self.send_json(serialize_itinerary(row, conn))
                return

            m = re.fullmatch(r"/api/itineraries/([a-zA-Z0-9-]+)", path)
            if m:
                conn.execute("DELETE FROM itineraries WHERE id = ?", (m.group(1),))
                conn.commit()
                self.send_json({"deleted": True})
                return

            m = re.fullmatch(r"/api/bookings/(\d+)", path)
            if m:
                conn.execute("DELETE FROM bookings WHERE id = ?", (int(m.group(1)),))
                conn.commit()
                self.send_json({"deleted": True})
                return

            self.send_json({"error": "Endpoint not found"}, 404)
        except Exception as exc:
            traceback.print_exc()
            self.send_json({"error": str(exc)}, 500)
        finally:
            conn.close()


def main() -> None:
    init_db()
    port = int(os.environ.get("PORT", "5050"))
    host = os.environ.get("HOST", "127.0.0.1")
    server = ThreadingHTTPServer((host, port), HeritageHandler)
    print(f"Virasat Heritage Server running at http://{host}:{port}")
    print(f"SQLite Database ready at: {DB_PATH}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down Virasat server...")
        server.server_close()


if __name__ == "__main__":
    main()
