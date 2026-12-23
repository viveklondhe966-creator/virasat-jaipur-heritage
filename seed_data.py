"""Seed data for Virasat — Jaipur Tourism & Local Heritage platform."""

ATTRACTIONS = [
    {
        "id": "amber-fort",
        "name": "Amber Fort & Palace",
        "local_name": "आमेर किला",
        "category": "Forts & Palaces",
        "era": "1592 CE",
        "district": "Amer Hills",
        "short_desc": "A sweeping hilltop citadel of honey sandstone and marble courtyards overlooking Maota Lake.",
        "full_desc": (
            "Perched high on the Aravalli ridge above Maota Lake, Amber Fort (Amer Fort) blends Rajput military "
            "grandeur with Mughal courtyard refinement. Founded by Raja Man Singh I in 1592, its four ascending "
            "courtyards lead from the ceremonial Suraj Pol to the dazzling Sheesh Mahal—the Hall of Mirrors—"
            "where a single candle flame scatters across thousands of convex glass mosaics."
        ),
        "highlights": [
            "Sheesh Mahal (Hall of Mirrors) inlaid with convex Belgian glass",
            "Diwan-i-Aam sandstone pillared pavilion facing Maota Lake",
            "Ganesh Pol frescoed gateway painted with natural vegetable pigments",
            "Secret underground tunnel connecting upward to Jaigarh Fort"
        ],
        "timings": "08:00 AM – 05:30 PM (Evening Light Show: 06:30 PM)",
        "duration_hours": 3.0,
        "fee_indian": 100,
        "fee_foreign": 550,
        "best_time": "Sunrise (07:30–10:00 AM)",
        "best_season": "October – March",
        "crowd_level": "High",
        "accessibility": "Partial — golf carts available to main courtyard",
        "lat": 26.9855,
        "lng": 75.8513,
        "map_x": 66,
        "map_y": 14,
        "image_url": "images/hero-amber-fort.jpg",
        "photographer": "Aarav Rathore",
        "tags": ["UNESCO", "Architecture", "Sunrise", "Must-See", "Photography"],
        "featured": 1,
        "audio_story": (
            "Listen closely near the Sukh Niwas courtyard: a clever gravity-fed channel carried cool lake breezes "
            "across carved marble water cascades, naturally dropping summer temperatures by nearly 6°C."
        ),
        "etiquette_tip": "Wear breathable cottons and grippy footwear; the ramp climb is steep and sunlit by late morning."
    },
    {
        "id": "hawa-mahal",
        "name": "Hawa Mahal",
        "local_name": "हवा महल",
        "category": "Forts & Palaces",
        "era": "1799 CE",
        "district": "Badi Choupar",
        "short_desc": "The iconic five-story honeycomb facade of 953 jharokha windows sculpted to catch desert breezes.",
        "full_desc": (
            "Commissioned in 1799 by Maharaja Sawai Pratap Singh and designed by Lal Chand Ustad, Hawa Mahal rises "
            "like a delicate pink terracotta crown above the bustling Badi Choupar street. Its 953 latticework "
            "jharokhas harnessed the Venturi effect to pull cool breezes through the chambers while allowing royal "
            "women to observe vibrant street processions unseen."
        ),
        "highlights": [
            "953 delicately carved red and pink sandstone jharokha windows",
            "No front staircase—access winds up sweeping rear courtyard ramps",
            "Stained glass Sharad & Ratan Mandir chambers glow at dawn",
            "Rooftop views framing Jantar Mantar and Nahargarh ridge"
        ],
        "timings": "09:00 AM – 05:00 PM",
        "duration_hours": 1.25,
        "fee_indian": 50,
        "fee_foreign": 200,
        "best_time": "Early Morning (07:30–09:00 AM)",
        "best_season": "October – March",
        "crowd_level": "Moderate",
        "accessibility": "Ground courtyard accessible; upper floors via sloped ramps",
        "lat": 26.9239,
        "lng": 75.8267,
        "map_x": 50,
        "map_y": 54,
        "image_url": "images/hawa-mahal.jpg",
        "photographer": "Meera Sen",
        "tags": ["UNESCO", "Architecture", "Sunrise", "Photography", "Must-See"],
        "featured": 1,
        "audio_story": (
            "The entire five-story monument stands just one room deep in places—making it one of the tallest "
            "structures in the world built without a traditional foundation."
        ),
        "etiquette_tip": "Cross the street to the elevated rooftop cafes for golden sunrise facade photographs before traffic builds."
    },
    {
        "id": "city-palace",
        "name": "City Palace",
        "local_name": "सिटी पैलेस",
        "category": "Forts & Palaces",
        "era": "1727 CE",
        "district": "Old City Core",
        "short_desc": "A living royal residence uniting ornate seasonal gates, textile galleries, and marble pavilions.",
        "full_desc": (
            "At the geometric heart of Jaipur’s walled city stands the City Palace, founded alongside the city "
            "itself by Maharaja Sawai Jai Singh II. Still home to Jaipur’s former royal family, its courtyards "
            "lead visitors through the four exquisitely painted gateways of Pritam Niwas Chowk, a museum of royal "
            "silks, historic weaponry, and two monumental sterling silver vessels listed in Guinness World Records."
        ),
        "highlights": [
            "Pritam Niwas Chowk’s four seasonal gates—Peacock, Lotus, Rose & Wave",
            "Mubarak Mahal welcome pavilion fusing Rajput, Mughal & Victorian craft",
            "Giant 1.6-meter sterling silver Gangajali water urns",
            "Royal textile & miniature manuscript galleries"
        ],
        "timings": "09:30 AM – 05:00 PM (Night Museum: 07:00 PM)",
        "duration_hours": 2.5,
        "fee_indian": 300,
        "fee_foreign": 1000,
        "best_time": "Morning (09:30–11:30 AM)",
        "best_season": "Year-round (best Nov–Feb)",
        "crowd_level": "Moderate",
        "accessibility": "Wheelchair-friendly main courtyards and ramps",
        "lat": 26.9258,
        "lng": 75.8237,
        "map_x": 45,
        "map_y": 50,
        "image_url": "images/city-palace.jpg",
        "photographer": "Devansh Joshi",
        "tags": ["UNESCO", "History", "Art", "Must-See", "Architecture"],
        "featured": 1,
        "audio_story": (
            "Look closely at the Peacock Gate (Mor Gate) in Pritam Niwas Chowk: its vivid blues, greens, and "
            "golds represent autumn and honor Lord Vishnu, welcoming the arrival of the monsoon retreat."
        ),
        "etiquette_tip": "Photography inside the museum textile halls is restricted; keep cameras ready for the exterior courtyards."
    },
    {
        "id": "jantar-mantar",
        "name": "Jantar Mantar",
        "local_name": "जंतर मंतर",
        "category": "Observatory & Temples",
        "era": "1734 CE",
        "district": "Old City Core",
        "short_desc": "A UNESCO open-air observatory housing the world’s largest stone sundial, accurate to two seconds.",
        "full_desc": (
            "Built by astronomer-king Sawai Jai Singh II between 1724 and 1734, Jantar Mantar is an extraordinary "
            "park of nineteen sculptural architectural instruments crafted from lime plaster, marble, and sandstone. "
            "Its centerpiece, the 27-meter Vrihat Samrat Yantra, casts a moving shadow accurate to roughly two seconds, "
            "while companion dials map zodiac ascendants, eclipses, and celestial altitudes."
        ),
        "highlights": [
            "Vrihat Samrat Yantra—the world’s largest monumental stone sundial",
            "Twelve Rashi Valaya zodiac dials aligned to individual ecliptic planes",
            "Jai Prakash Yantra sunken marble hemisphere for celestial coordinates",
            "Live shadow demonstration readings best viewed at solar noon"
        ],
        "timings": "09:00 AM – 04:30 PM",
        "duration_hours": 1.5,
        "fee_indian": 50,
        "fee_foreign": 200,
        "best_time": "Midday (11:30 AM–01:00 PM)",
        "best_season": "October – March",
        "crowd_level": "Moderate",
        "accessibility": "Flat paved pathways across the entire complex",
        "lat": 26.9248,
        "lng": 75.8246,
        "map_x": 48,
        "map_y": 53,
        "image_url": "images/jantar-mantar.jpg",
        "photographer": "Kabir Mehta",
        "tags": ["UNESCO", "Science", "Architecture", "History"],
        "featured": 1,
        "audio_story": (
            "Sawai Jai Singh II distrusted small brass European astrolabes because of metal wear. His solution "
            "was monumental masonry—building dials so large that even subtle sky shifts became clearly visible."
        ),
        "etiquette_tip": "Hire an accredited observatory guide at the gate for 30 minutes—the geometry comes alive instantly."
    },
    {
        "id": "panna-meena-kund",
        "name": "Panna Meena ka Kund",
        "local_name": "पन्ना मीणा का कुंड",
        "category": "Stepwells",
        "era": "16th Century",
        "district": "Amer Village",
        "short_desc": "A mesmerizing square stepwell of criss-crossing golden staircases built for rainwater harvesting.",
        "full_desc": (
            "Tucked quietly behind Amber’s main boulevard, Panna Meena ka Kund is an architectural poem of symmetry "
            "and hydraulic engineering. Constructed in the 16th century to capture scarce monsoon rains for Amer’s "
            "residents, its octagonal corner pavilions and geometric double staircases produce hypnotic shadow grids "
            "throughout the morning hours."
        ),
        "highlights": [
            "Signature diamond-pattern zig-zag flights across three sandstone walls",
            "Traditional octagonal chhatris perched on the upper promenade",
            "Adjacent serene courtyard of the ancient Bihariji Temple",
            "Cooler micro-climate created by shaded stone depth"
        ],
        "timings": "07:00 AM – 06:00 PM",
        "duration_hours": 0.75,
        "fee_indian": 0,
        "fee_foreign": 0,
        "best_time": "Morning (07:30–09:30 AM)",
        "best_season": "August – March",
        "crowd_level": "Low",
        "accessibility": "Upper viewing terrace is accessible at street level",
        "lat": 26.9927,
        "lng": 75.8543,
        "map_x": 72,
        "map_y": 11,
        "image_url": "images/stepwell.jpg",
        "photographer": "Ananya Verma",
        "tags": ["Photography", "Hidden Gem", "Architecture", "Free Entry"],
        "featured": 1,
        "audio_story": (
            "Local folklore claims no one can descend and ascend the exact same set of steps without pausing—"
            "a playful reminder of how intricately its triangular landings interlock."
        ),
        "etiquette_tip": "Descending below the top perimeter rail is restricted to preserve the stone. Respect the guard’s instructions."
    },
    {
        "id": "jal-mahal",
        "name": "Jal Mahal",
        "local_name": "जल महल",
        "category": "Nature & Lakes",
        "era": "1734 CE",
        "district": "Man Sagar Lake",
        "short_desc": "A sandstone water palace appearing to float effortlessly on the still mirror of Man Sagar Lake.",
        "full_desc": (
            "En route to Amber Fort, Jal Mahal rises symmetrically from the center of Man Sagar Lake against the "
            "dramatic silhouette of Nahargarh ridge. While five stories tall, four levels rest calmly submerged "
            "beneath the waterline, keeping its royal pavilion cool even in May heat. The lakeside promenade is a "
            "favorite dusk gathering spot for birdwatchers spotting herons, kingfishers, and migratory flamingos."
        ),
        "highlights": [
            "Mirror-like twilight reflections framed by Aravalli peaks",
            "Lakeside walking promenade lined with brass-lantern viewpoints",
            "Migratory bird sanctuary attracting grey herons and painted storks",
            "Open-air craft stalls along the dusk footpath"
        ],
        "timings": "Promenade open 24 hours (Best lit: 06:00–09:30 PM)",
        "duration_hours": 0.75,
        "fee_indian": 0,
        "fee_foreign": 0,
        "best_time": "Twilight / Blue Hour (05:45–07:00 PM)",
        "best_season": "November – February",
        "crowd_level": "Moderate",
        "accessibility": "Fully flat paved lakeside promenade",
        "lat": 26.9535,
        "lng": 75.8462,
        "map_x": 62,
        "map_y": 32,
        "image_url": "images/jal-mahal.jpg",
        "photographer": "Rohan Kapoor",
        "tags": ["Nature", "Sunset", "Photography", "Free Entry"],
        "featured": 0,
        "audio_story": (
            "Wait for the wind to drop just after sunset: when Man Sagar turns glassy, the palace’s warm "
            "amber arches double cleanly into a floating diamond on the water."
        ),
        "etiquette_tip": "Boat access to the palace interior is closed to preserve lake ecology; enjoy the wide stone promenade."
    },
    {
        "id": "nahargarh-fort",
        "name": "Nahargarh Fort",
        "local_name": "नाहरगढ़ किला",
        "category": "Forts & Palaces",
        "era": "1734 CE",
        "district": "Aravalli Ridge",
        "short_desc": "A cliff-edge retreat offering Jaipur’s finest golden-hour panorama over the glowing Pink City.",
        "full_desc": (
            "Standing sentinel along the Aravalli escarpment, Nahargarh Fort formed the northern defense ring alongside "
            "Amber and Jaigarh. Unlike the stern military bastions nearby, its interior Madhavendra Bhawan holds "
            "twelve identical sunlit queen suites painted in delicate floral murals, linked by hidden corridors "
            "and broad rooftop terraces that capture unforgettable sunsets."
        ),
        "highlights": [
            "Sweeping 270° sunset panorama over the entire walled city",
            "Madhavendra Bhawan’s frescoed courtyards and turquoise ceilings",
            "Historic rainwater collection stepped baori at the upper gate",
            "Scenic hilltop winding drive through forest canopy"
        ],
        "timings": "10:00 AM – 05:30 PM (Sunset terrace open until 09:00 PM)",
        "duration_hours": 2.0,
        "fee_indian": 50,
        "fee_foreign": 200,
        "best_time": "Sunset (04:45–06:30 PM)",
        "best_season": "September – March",
        "crowd_level": "Moderate",
        "accessibility": "Vehicle access reaches near top; uneven stone stairs inside",
        "lat": 26.9373,
        "lng": 75.8155,
        "map_x": 30,
        "map_y": 38,
        "image_url": "images/nahargarh-sunset.jpg",
        "photographer": "Aarav Rathore",
        "tags": ["Sunset", "Architecture", "Photography", "Must-See"],
        "featured": 0,
        "audio_story": (
            "Its name means 'Abode of Tigers'—inspired by a local legend of Prince Nahar Singh Bhomia, whose "
            "protective spirit was honored with a small shrine before the walls could stay standing."
        ),
        "etiquette_tip": "Arrange a return cab beforehand if staying past sunset, as downhill rides fill quickly at dusk."
    },
    {
        "id": "johari-bazaar",
        "name": "Johari Bazaar",
        "local_name": "जौहरी बाजार",
        "category": "Bazaars & Crafts",
        "era": "1727 CE",
        "district": "Walled City",
        "short_desc": "Jaipur’s historic jewelers’ boulevard glowing with terracotta arches, silks, and artisan lanes.",
        "full_desc": (
            "One of the earliest planned market streets in India, Johari Bazaar anchors Jaipur’s centuries-old "
            "heritage in Kundan jewelry, hand-cut gemstones, bandhani tie-dye textiles, and spice merchants. Every "
            "arched arcade follows the 1876 uniform terracotta-pink facade code, spilling out into narrow side "
            "alleys (galis) where master silversmiths and sweetmakers work in family-run workshops."
        ),
        "highlights": [
            "Centuries-old Kundan, Meenakari & uncut Polki jewelry ateliers",
            "Iconic Haldiyon Ka Rasta lane for textiles, tassels & lac bangles",
            "Heritage sweet houses serving fresh warm ghevar and lassi",
            "Uniform pink arched colonnades bathed in late-afternoon light"
        ],
        "timings": "10:30 AM – 09:00 PM (Most shops closed Sundays)",
        "duration_hours": 2.0,
        "fee_indian": 0,
        "fee_foreign": 0,
        "best_time": "Late Afternoon (04:30–07:00 PM)",
        "best_season": "October – March",
        "crowd_level": "High",
        "accessibility": "Pedestrian arcade with gentle curbs; rickshaws available",
        "lat": 26.9196,
        "lng": 75.8266,
        "map_x": 52,
        "map_y": 63,
        "image_url": "images/johari-bazaar.jpg",
        "photographer": "Meera Sen",
        "tags": ["Crafts", "Food", "Shopping", "Free Entry", "UNESCO"],
        "featured": 0,
        "audio_story": (
            "In 1876, Maharaja Ram Singh ordered the entire walled city painted warm terracotta pink—traditionally "
            "the color of hospitality—to welcome visiting dignitaries. The shade became Jaipur’s timeless signature."
        ),
        "etiquette_tip": "Carry small INR notes for street snacks and auto rides, and ask politely before photographing artisans."
    },
    {
        "id": "sanganer-crafts",
        "name": "Sanganer Block Print Quarter",
        "local_name": "सांगानेर हस्तशिल्प",
        "category": "Bazaars & Crafts",
        "era": "16th Century",
        "district": "Sanganer",
        "short_desc": "A living craft village preserving 500-year-old wooden hand block printing and handmade paper.",
        "full_desc": (
            "Just south of the old city, Sanganer hums with the rhythmic thud of seasoned teakwood blocks pressing "
            "natural madder, indigo, and turmeric pigments onto crisp cotton. Visitors can observe fifth-generation "
            "Chhipa printers register four-color floral motifs entirely by eye, and even stamp their own linen scarf "
            "in a hands-on heritage studio session."
        ),
        "highlights": [
            "Live demonstrations of natural indigo, pomegranate & iron-rust dyes",
            "Hands-on 90-minute scarf printing workshops with master artisans",
            "Traditional cotton-rag handmade paper mills (kagzi craft)",
            "Terrace drying yards draped in billowing botanical fabrics"
        ],
        "timings": "09:30 AM – 06:00 PM (Mon–Sat)",
        "duration_hours": 2.0,
        "fee_indian": 200,
        "fee_foreign": 450,
        "best_time": "Morning (09:30–12:00 PM)",
        "best_season": "Year-round",
        "crowd_level": "Low",
        "accessibility": "Ground-floor workshop rooms accessible directly from lane",
        "lat": 26.8205,
        "lng": 75.7885,
        "map_x": 38,
        "map_y": 90,
        "image_url": "images/block-printing.jpg",
        "photographer": "Priya Nair",
        "tags": ["Crafts", "Workshop", "Hidden Gem", "Family"],
        "featured": 0,
        "audio_story": (
            "A single intricate floral bedsheet can require over 1,200 exact hand-stamped impressions—with only "
            "a millimeter of alignment tolerance kept purely by muscle memory."
        ),
        "etiquette_tip": "Book a small family workshop directly so your ticket fee supports artisans and funds natural dye pools."
    },
    {
        "id": "albert-hall-museum",
        "name": "Albert Hall Museum",
        "local_name": "अल्बर्ट हॉल संग्रहालय",
        "category": "Observatory & Temples",
        "era": "1887 CE",
        "district": "Ram Niwas Garden",
        "short_desc": "Rajasthan’s oldest museum housed in an exquisite Indo-Saracenic sandstone palace lit golden at dusk.",
        "full_desc": (
            "Designed by Sir Samuel Swinton Jacob and opened to the public in 1887, Albert Hall sits framed by "
            "the leafy gardens of Ram Niwas Bagh. Its soaring stone chhatris, arched loggias, and carved balconies "
            "shelter an extraordinary collection of Persian carpets, miniature paintings, ivory carvings, folk "
            "instruments, metalware, and an authentic Egyptian mummy preserved since 1888."
        ),
        "highlights": [
            "Rare 17th-century Persian Garden Carpet depicting royal orchards",
            "Sculptural Indo-Saracenic architecture dazzling under night floodlights",
            "Extensive galleries of Rajasthani tribal jewelry & clay pottery",
            "Peaceful evening courtyard surrounding Ram Niwas lawns"
        ],
        "timings": "09:00 AM – 05:00 PM & Night Viewing: 07:00 – 10:00 PM",
        "duration_hours": 1.5,
        "fee_indian": 40,
        "fee_foreign": 300,
        "best_time": "Twilight / Night Viewing (06:30–08:30 PM)",
        "best_season": "Year-round",
        "crowd_level": "Low",
        "accessibility": "Ground galleries ramped; elevators available for upper wings",
        "lat": 26.9116,
        "lng": 75.8195,
        "map_x": 46,
        "map_y": 76,
        "image_url": "images/albert-hall.jpg",
        "photographer": "Kabir Mehta",
        "tags": ["History", "Architecture", "Art", "Night View"],
        "featured": 0,
        "audio_story": (
            "At twilight, hundreds of warm uplights turn the pale sandstone facade into glowing amber lace—making "
            "it Jaipur’s most dramatic evening architectural walk."
        ),
        "etiquette_tip": "Use the Composite Heritage Ticket if visiting Amber, Hawa Mahal, Jantar Mantar, and Nahargarh within 2 days."
    },
    {
        "id": "royal-culinary-trail",
        "name": "Old City Culinary Trail",
        "local_name": "राजस्थानी स्वाद यात्रा",
        "category": "Bazaars & Crafts",
        "era": "Living Tradition",
        "district": "Chaura Rasta & Johari",
        "short_desc": "A guided evening tasting of brass-plate royal thalis, dal baati churma, kachoris, and saffron lassi.",
        "full_desc": (
            "Rajasthani gastronomy evolved to thrive amid desert climates—pairing slow-roasted grains, clarified "
            "ghee, sun-dried desert beans (ker sangri), saffron, and cooling spiced buttermilk. This curated dusk "
            "walking trail connects century-old family kitchens across Chaura Rasta and MI Road, culminating in "
            "a candlelit brass-plate thali experience."
        ),
        "highlights": [
            "Crisp wood-fired pyaz kachori with tangy tamarind chutney",
            "Clay-cup (kulhad) thick creamy lassi topped with malai",
            "Authentic dal baati churma & slow-simmered gatte ki sabzi",
            "Storytelling about royal spice routes and fasting sweets"
        ],
        "timings": "05:00 PM – 08:30 PM (Evening Walks)",
        "duration_hours": 2.5,
        "fee_indian": 650,
        "fee_foreign": 1200,
        "best_time": "Evening (05:30–08:00 PM)",
        "best_season": "October – March",
        "crowd_level": "Moderate",
        "accessibility": "Flat paved old-city lanes with seated tasting stops",
        "lat": 26.9175,
        "lng": 75.8180,
        "map_x": 42,
        "map_y": 68,
        "image_url": "images/rajasthani-thali.jpg",
        "photographer": "Ananya Verma",
        "tags": ["Food", "Culture", "Evening", "Family"],
        "featured": 1,
        "audio_story": (
            "Traditional baatis were originally buried under glowing camel-dung embers so travelers could carry "
            "unspoiled meals across desert trade trails for days."
        ),
        "etiquette_tip": "Arrive lightly hungry and mention spice preferences before ordering—most historic kitchens gladly tailor heat."
    },
]

HISTORY_TIMELINE = [
    {
        "id": "era-1592",
        "year": "1592",
        "title": "Citadel of the Kachwahas",
        "subtitle": "Amber Fort rises over the Aravalli hills",
        "summary": (
            "Before Jaipur existed on the plains, the royal capital flourished inside the mountain valley of Amer. "
            "Raja Man Singh I laid the foundations of Amber Fort in warm sandstone and white marble, pairing "
            "fortified watchtowers with delicate mirrored halls and intricate gravity-fed water stepwells."
        ),
        "key_fact": "Amer’s fortified walls stretch nearly 12 kilometers across rugged ridgelines.",
        "image_url": "images/hero-amber-fort.jpg",
        "landmark_id": "amber-fort"
    },
    {
        "id": "era-1727",
        "year": "1727",
        "title": "Birth of the Planned City",
        "subtitle": "Vastu Shastra meets astronomical urban design",
        "summary": (
            "Seeking a broader water-secured valley for trade and science, Maharaja Sawai Jai Singh II partnered "
            "with Bengali architect Vidyadhar Bhattacharya to design Jaipur on a nine-square grid aligned strictly "
            "to the cardinal points. Wide boulevards, seven fortified gates, and shaded market arcades became "
            "a benchmark of early modern urban planning."
        ),
        "key_fact": "Built in just four years, Jaipur was South Asia’s first strictly grid-planned city.",
        "image_url": "images/city-palace.jpg",
        "landmark_id": "city-palace"
    },
    {
        "id": "era-1734",
        "year": "1734",
        "title": "Stone Instruments of the Sky",
        "subtitle": "Jantar Mantar maps the cosmos in marble",
        "summary": (
            "Passionate about mathematics and astronomy, Jai Singh II built five observatories across northern "
            "India, making Jaipur’s Jantar Mantar the grandest of all. Monumental masonry dials allowed court "
            "scholars to forecast monsoons, planetary transits, and eclipses with remarkable naked-eye precision."
        ),
        "key_fact": "Its Samrat Yantra gnomon rises 27 meters high—tall as a nine-story building.",
        "image_url": "images/jantar-mantar.jpg",
        "landmark_id": "jantar-mantar"
    },
    {
        "id": "era-1799",
        "year": "1799",
        "title": "The Palace of Winds",
        "subtitle": "Passive cooling architecture becomes an icon",
        "summary": (
            "In 1799, Maharaja Sawai Pratap Singh unveiled Hawa Mahal—five slender tiers adorned with 953 carved "
            "lattice screens. Engineered purely for natural airflow and delicate beauty, it turned the pink "
            "facade code (later standardized in 1876) into one of the most recognizable silhouettes on earth."
        ),
        "key_fact": "Air passing through the tiny carved lattices naturally cools by 3–5°C during peak heat.",
        "image_url": "images/hawa-mahal.jpg",
        "landmark_id": "hawa-mahal"
    },
    {
        "id": "era-1887",
        "year": "1887",
        "title": "The Terracotta Renaissance",
        "subtitle": "Indo-Saracenic craft & living bazaars",
        "summary": (
            "During Maharaja Ram Singh’s era, Jaipur embraced warm terracotta pink paint across every market street "
            "as a gesture of royal welcome, founded the Maharaja’s School of Arts, and opened the ornate Albert Hall "
            "Museum to celebrate local weavers, stone carvers, potters, and enamel jewelers."
        ),
        "key_fact": "Even today, municipal bylaws preserve the terracotta-pink facade hue inside the Old City.",
        "image_url": "images/albert-hall.jpg",
        "landmark_id": "albert-hall-museum"
    },
    {
        "id": "era-2019",
        "year": "2019",
        "title": "UNESCO World Heritage City",
        "subtitle": "A living museum of living crafts",
        "summary": (
            "Recognized globally in July 2019, the Walled City of Jaipur earned UNESCO World Heritage status not "
            "just for its palaces, but for its unbroken living heritage—where centuries-old guilds of jewelers, "
            "block printers, brass workers, and sweetmakers still animate the exact avenues planned in 1727."
        ),
        "key_fact": "Jaipur is home to over 2,000 protected heritage structures within its original gates.",
        "image_url": "images/johari-bazaar.jpg",
        "landmark_id": "johari-bazaar"
    },
]

TRAVEL_GUIDES = [
    {
        "id": "guide-48-hours",
        "category": "Itinerary Blueprint",
        "title": "The Unhurried 48 Hours in Jaipur",
        "subtitle": "How to pair iconic royal forts with quiet stepwells and golden-hour terraces without rushing.",
        "read_time": "6 min read",
        "author": "Kavya Rathore",
        "published": "Autumn Edition",
        "image_url": "images/nahargarh-sunset.jpg",
        "summary": "A balanced sunrise-to-dusk blueprint designed around light, shade, and crowd rhythms.",
        "sections": [
            {
                "heading": "Day 1: The Royal Core & Old City Light",
                "body": "Start at Hawa Mahal at 7:30 AM before traffic wakes the street, enjoying chai from an upper balcony overlooking the sunlit pink facade. Walk five minutes west to City Palace when gates open at 9:30 AM, then catch solar noon shadows inside Jantar Mantar. Reserve late afternoon for Johari Bazaar and a brass-plate Rajasthani thali."
            },
            {
                "heading": "Day 2: Hills, Water & Stepwells",
                "body": "Head north early for Panna Meena ka Kund and Amber Fort by 8:00 AM, when Maota Lake still holds mirror reflections. Pause for lunch along the valley, drift past Jal Mahal at golden hour, and climb Nahargarh Fort ramparts in time for sunset over the city lights."
            },
            {
                "heading": "Pro Timing Tip",
                "body": "Always buy the 2-day Composite Heritage Ticket—it covers Amber Fort, Hawa Mahal, Jantar Mantar, Nahargarh Fort, and Albert Hall Museum in one seamless QR pass, saving both money and ticket-queue time."
            }
        ],
        "tips": [
            "Start outdoor monuments before 9:00 AM between March and October.",
            "Keep a lightweight scarf for sunny courtyards and temple entry.",
            "Book evening heritage walks on weekdays for quieter artisan lanes."
        ]
    },
    {
        "id": "guide-photography",
        "category": "Photography Guide",
        "title": "Chasing Golden Light Across the Pink City",
        "subtitle": "Exact directions, focal lengths, and quiet morning angles for timeless architectural frames.",
        "read_time": "5 min read",
        "author": "Aarav Rathore",
        "published": "Visual Field Notes",
        "image_url": "images/stepwell.jpg",
        "summary": "Where to stand at sunrise, solar noon, and blue hour for crisp, natural compositions.",
        "sections": [
            {
                "heading": "Sunrise (06:45–08:15 AM)",
                "body": "Hawa Mahal faces due east, illuminating every carved lattice in warm salmon pink within minutes of sunrise. Likewise, the eastern steps of Panna Meena ka Kund catch crisp diagonal shadows that highlight its symmetrical diamond geometry."
            },
            {
                "heading": "Twilight & Blue Hour (05:45–07:00 PM)",
                "body": "Jal Mahal and Albert Hall Museum shine brightest right after dusk when ambient indigo sky balances warm sandstone floodlights. Bring a mini tripod or steady ledge for clean long-exposure reflections."
            }
        ],
        "tips": [
            "Use a 24–70mm lens to frame full courtyard gates without distortion.",
            "Avoid harsh midday glare—save 12:30–3:00 PM for indoor museums & lunch.",
            "Always request consent before close-up portraits of street vendors."
        ]
    },
    {
        "id": "guide-living-crafts",
        "category": "Craft & Culture",
        "title": "Inside Jaipur’s Living Craft Guilds",
        "subtitle": "Where to meet authentic block printers, blue potters, and enamel jewelers directly.",
        "read_time": "7 min read",
        "author": "Priya Nair",
        "published": "Artisan Stories",
        "image_url": "images/block-printing.jpg",
        "summary": "How to distinguish true handmade heirloom craft from factory imitations—and support local makers.",
        "sections": [
            {
                "heading": "Sanganer & Bagru Hand Block Printing",
                "body": "Look at the reverse side of cotton textiles: genuine hand-blocked cloth shows gentle ink bleed and tiny organic alignment nuances between carved wooden stamps. Natural indigo, iron, and madder dyes soften beautifully with every wash."
            },
            {
                "heading": "Kundan & Meenakari Enamelware",
                "body": "Step off the main Johari boulevard into side lanes where family workshops fuse luminous mineral enamels on the hidden back of gold pendants—a tradition honoring beauty visible only to the wearer."
            }
        ],
        "tips": [
            "Ask to see the carved teak blocks or potter’s quartz dough—real ateliers love sharing process.",
            "Pack textiles flat in tissue to protect natural vegetable-dye luster."
        ]
    },
    {
        "id": "guide-culinary",
        "category": "Food & Drink",
        "title": "A Taste of Royal & Street Jaipur",
        "subtitle": "From sunrise saffron jalebis to slow-cooked dal baati churma served on brass plates.",
        "read_time": "4 min read",
        "author": "Ananya Verma",
        "published": "Culinary Dispatch",
        "image_url": "images/rajasthani-thali.jpg",
        "summary": "An essential checklist of regional dishes, safe drinking tips, and vegetarian gems.",
        "sections": [
            {
                "heading": "Must-Try Classic Dishes",
                "body": "Never leave without trying warm dal baati churma (crushed wheat balls bathed in ghee with spiced lentils), crisp pyaz kachori stuffed with caramelized onions, ker sangri desert beans, and gatte ki sabzi in tangy yogurt gravy."
            },
            {
                "heading": "Sweet Finishes & Kulhad Lassi",
                "body": "Mid-morning belongs to thick sweet lassi served in earthy unglazed clay cups that lend a faint petrichor aroma. In winter months, look for honeycomb ghevar dressed with pistachio slivers and silver leaf."
            }
        ],
        "tips": [
            "Follow busy local family queues—high turnover guarantees piping-fresh batches.",
            "Stick to sealed filtered water and freshly boiled masala chai."
        ]
    },
]

GALLERY_PHOTOS = [
    {
        "id": "gal-01",
        "title": "Amber Fort Dawn Mirror",
        "location": "Amber Fort, Amer Hills",
        "category": "Forts & Palaces",
        "caption": "Morning light settles across Maota Lake, turning the honey sandstone ramparts into a calm mirror reflection.",
        "image_url": "images/hero-amber-fort.jpg",
        "photographer": "Aarav Rathore",
        "camera": "Canon R5 · 35mm · f/8 · 1/125s",
        "attraction_id": "amber-fort",
        "likes": 184,
        "aspect": "wide"
    },
    {
        "id": "gal-02",
        "title": "953 Windows of Wind",
        "location": "Hawa Mahal, Badi Choupar",
        "category": "Architecture",
        "caption": "Crisp eastern dawn sculpts relief across the delicate pink latticework of Maharaja Pratap Singh’s crown jewel.",
        "image_url": "images/hawa-mahal.jpg",
        "photographer": "Meera Sen",
        "camera": "Sony A7IV · 50mm · f/5.6 · 1/400s",
        "attraction_id": "hawa-mahal",
        "likes": 246,
        "aspect": "tall"
    },
    {
        "id": "gal-03",
        "title": "The Autumn Peacock Gate",
        "location": "City Palace, Pritam Niwas Chowk",
        "category": "Architecture",
        "caption": "Emerald, turquoise, and marigold mineral pigments welcome morning light inside the royal inner courtyard.",
        "image_url": "images/city-palace.jpg",
        "photographer": "Devansh Joshi",
        "camera": "Nikon Z7 · 28mm · f/4 · 1/200s",
        "attraction_id": "city-palace",
        "likes": 212,
        "aspect": "square"
    },
    {
        "id": "gal-04",
        "title": "Shadows of Solar Noon",
        "location": "Jantar Mantar Observatory",
        "category": "Architecture",
        "caption": "The giant marble quadrant of Samrat Yantra transforms sunlight into pure architectural geometry.",
        "image_url": "images/jantar-mantar.jpg",
        "photographer": "Kabir Mehta",
        "camera": "Leica SL2 · 24mm · f/11 · 1/500s",
        "attraction_id": "jantar-mantar",
        "likes": 139,
        "aspect": "square"
    },
    {
        "id": "gal-05",
        "title": "Stairways to Jade Water",
        "location": "Panna Meena ka Kund",
        "category": "Stepwells",
        "caption": "Sixteenth-century symmetry engineered to cradle monsoon rain and carve quiet shade from desert heat.",
        "image_url": "images/stepwell.jpg",
        "photographer": "Ananya Verma",
        "camera": "Fujifilm X-T5 · 23mm · f/6.4 · 1/320s",
        "attraction_id": "panna-meena-kund",
        "likes": 298,
        "aspect": "tall"
    },
    {
        "id": "gal-06",
        "title": "Palace Adrift at Dusk",
        "location": "Jal Mahal, Man Sagar Lake",
        "category": "Forts & Palaces",
        "caption": "As Aravalli peaks fade into soft violet mist, Jal Mahal’s warm lanterns double on glassy water.",
        "image_url": "images/jal-mahal.jpg",
        "photographer": "Rohan Kapoor",
        "camera": "Sony A7RV · 85mm · f/4 · 1/15s",
        "attraction_id": "jal-mahal",
        "likes": 267,
        "aspect": "wide"
    },
    {
        "id": "gal-07",
        "title": "Sunset Over the Pink City",
        "location": "Nahargarh Fort Ramparts",
        "category": "Forts & Palaces",
        "caption": "A golden dusk curtain settles over the planned 1727 avenues seen from the tiger ridge.",
        "image_url": "images/nahargarh-sunset.jpg",
        "photographer": "Aarav Rathore",
        "camera": "Canon R5 · 70mm · f/7.1 · 1/250s",
        "attraction_id": "nahargarh-fort",
        "likes": 229,
        "aspect": "wide"
    },
    {
        "id": "gal-08",
        "title": "Lanterns of Johari",
        "location": "Johari Bazaar, Walled City",
        "category": "Culture & Craft",
        "caption": "Brass lamps, embroidered silks, and marigold petals spill beneath historic terracotta arcades.",
        "image_url": "images/johari-bazaar.jpg",
        "photographer": "Meera Sen",
        "camera": "Fujifilm X100VI · 35mm · f/2.8 · 1/160s",
        "attraction_id": "johari-bazaar",
        "likes": 173,
        "aspect": "square"
    },
    {
        "id": "gal-09",
        "title": "Carved Teak & Indigo",
        "location": "Sanganer Artisan Studio",
        "category": "Culture & Craft",
        "caption": "Fifth-generation block printers layer natural botanical pigments across unbleached cotton by hand.",
        "image_url": "images/block-printing.jpg",
        "photographer": "Priya Nair",
        "camera": "Sony A7IV · 50mm · f/2.2 · 1/200s",
        "attraction_id": "sanganer-crafts",
        "likes": 195,
        "aspect": "square"
    },
    {
        "id": "gal-10",
        "title": "Royal Brass Thali",
        "location": "Old City Culinary Walk",
        "category": "Cuisine",
        "caption": "Slow-simmered dal baati churma, desert ker sangri, and saffron kheer served in heirloom brassware.",
        "image_url": "images/rajasthani-thali.jpg",
        "photographer": "Ananya Verma",
        "camera": "Canon R6 · 50mm · f/3.5 · 1/100s",
        "attraction_id": "royal-culinary-trail",
        "likes": 221,
        "aspect": "square"
    },
    {
        "id": "gal-11",
        "title": "Indo-Saracenic Blue Hour",
        "location": "Albert Hall Museum",
        "category": "Architecture",
        "caption": "Golden uplights trace every sandstone arch and chhatri dome beneath the indigo twilight sky.",
        "image_url": "images/albert-hall.jpg",
        "photographer": "Kabir Mehta",
        "camera": "Nikon Z8 · 24mm · f/8 · 2.0s",
        "attraction_id": "albert-hall-museum",
        "likes": 208,
        "aspect": "wide"
    },
]

SEED_REVIEWS = [
    ("amber-fort", "Elena Vance", "London, UK", 5, "Arrive before 8 AM—we watched sunlight sweep over the Sheesh Mahal with almost no crowds. Truly unforgettable."),
    ("amber-fort", "Raghav Sharma", "Delhi, India", 5, "The architecture and views of Maota Lake are breathtaking. The golf cart option helped my grandparents enjoy every courtyard."),
    ("hawa-mahal", "Sofia Lindholm", "Stockholm, Sweden", 5, "Sitting across the street at sunrise with masala chai watching the pink windows glow is a core travel memory."),
    ("city-palace", "Vikram Desai", "Mumbai, India", 5, "Pritam Niwas Chowk’s peacock gate is even richer in person. The royal textile collection deserves at least an hour."),
    ("jantar-mantar", "Dr. Harish Patel", "Ahmedabad, India", 5, "Still accurate to the exact minute nearly 300 years later! Taking a short guided tour makes the science thrilling."),
    ("panna-meena-kund", "Chloe Moreau", "Lyon, France", 5, "So peaceful compared to the main fort. The geometric steps in early morning light look like an Escher drawing."),
    ("jal-mahal", "Arjun Nair", "Bengaluru, India", 4, "Magical right around 6:15 PM when the facade lamps flicker on and reflect across the quiet water."),
    ("nahargarh-fort", "Tanya Kulkarni", "Pune, India", 5, "Hands down the finest sunset viewpoint in Rajasthan. The breeze over the pink skyline at dusk is unbeatable."),
    ("johari-bazaar", "Nikhil Gupta", "Kolkata, India", 5, "Pure atmosphere—warm arched lanes, incredible lac bangles, and the friendliest sweet shops tucked down side alleys."),
    ("sanganer-crafts", "Maya Krishnan", "Chennai, India", 5, "Printing our own natural-dye cotton scarf beside a master Chhipa printer was the absolute highlight of our trip."),
    ("albert-hall-museum", "Marcus Weber", "Munich, Germany", 5, "Visit right before sunset and walk outside as the entire building turns golden against the blue sky."),
    ("royal-culinary-trail", "Ishita Bose", "Hyderabad, India", 5, "The dal baati churma and kulhad lassi were extraordinary. Loved hearing the desert history behind every recipe."),
]

DEFAULT_ITINERARY = {
    "id": "itin-signature-3day",
    "title": "Signature Jaipur Heritage Escape",
    "traveler_style": "Balanced Culture & Photography",
    "days": 3,
    "share_code": "VIR-JPR3",
    "notes": "Our curated 3-day route moving smoothly from sunrise icons to living craft studios.",
    "items": [
        {"attraction_id": "hawa-mahal", "day": 1, "slot": "Morning", "sort_order": 1, "note": "Arrive 7:30 AM for eastern sunrise light & balcony chai."},
        {"attraction_id": "city-palace", "day": 1, "slot": "Morning", "sort_order": 2, "note": "Explore Pritam Niwas Chowk gates & textile museum."},
        {"attraction_id": "jantar-mantar", "day": 1, "slot": "Afternoon", "sort_order": 3, "note": "Watch the Samrat Yantra shadow tick at solar noon."},
        {"attraction_id": "johari-bazaar", "day": 1, "slot": "Evening", "sort_order": 4, "note": "Stroll under lit pink arches for crafts & lac bangles."},
        {"attraction_id": "panna-meena-kund", "day": 2, "slot": "Morning", "sort_order": 1, "note": "Quiet morning architectural walk around the stepwell."},
        {"attraction_id": "amber-fort", "day": 2, "slot": "Morning", "sort_order": 2, "note": "Take the Suraj Pol ramp up to the Sheesh Mahal."},
        {"attraction_id": "jal-mahal", "day": 2, "slot": "Afternoon", "sort_order": 3, "note": "Calm lakeside photo pause & migratory birdwatching."},
        {"attraction_id": "nahargarh-fort", "day": 2, "slot": "Evening", "sort_order": 4, "note": "Catch golden sunset over the entire walled city."},
        {"attraction_id": "sanganer-crafts", "day": 3, "slot": "Morning", "sort_order": 1, "note": "Try hands-on natural-dye wooden block printing."},
        {"attraction_id": "albert-hall-museum", "day": 3, "slot": "Afternoon", "sort_order": 2, "note": "See the Persian Garden Carpet & stay for dusk lights."},
        {"attraction_id": "royal-culinary-trail", "day": 3, "slot": "Evening", "sort_order": 3, "note": "Close the journey with a royal brass-plate thali."},
    ]
}

VISITOR_INFO = {
    "weather_advisory": {
        "season": "Peak Heritage Season",
        "temp_range": "14°C – 26°C",
        "condition": "Crisp & Sunny",
        "best_window": "October – March",
        "crowd_index": "Moderate",
        "sunrise": "07:08 AM",
        "sunset": "05:42 PM",
        "tip": "Layer a light shawl for crisp morning ramparts and dusk rooftop views."
    },
    "composite_pass": {
        "name": "Jaipur 2-Day Composite Heritage Pass",
        "indian_price": 300,
        "foreign_price": 1000,
        "student_discount_pct": 50,
        "includes": ["Amber Fort", "Hawa Mahal", "Jantar Mantar", "Nahargarh Fort", "Albert Hall Museum", "Isarlat"],
        "validity": "Valid for 2 consecutive calendar days from selected start date"
    },
    "transport": [
        {"mode": "Jaipur Metro (Pink Line)", "cost": "₹10 – ₹25", "best_for": "Bypassing traffic into Badi Choupar & Old City", "duration": "Fast & AC"},
        {"mode": "Licensed E-Rickshaw", "cost": "₹40 – ₹120", "best_for": "Short hops between Hawa Mahal, City Palace & Bazaars", "duration": "Eco-friendly"},
        {"mode": "App Cab / Private Chauffeur", "cost": "₹1,400 – ₹2,200 / day", "best_for": "Amber Fort, Panna Meena Stepwell, Jal Mahal & Nahargarh", "duration": "Comfortable"},
        {"mode": "Guided Heritage Walk", "cost": "₹450 – ₹850", "best_for": "Stories, hidden havelis, culinary alleys & artisan studios", "duration": "2–3 hours"},
    ],
    "emergency": [
        {"label": "Tourist Assistance Helpline", "number": "1363 / 1800-11-1363", "hours": "24×7 Toll-Free"},
        {"label": "Rajasthan Tourist Police", "number": "112 / 0141-2222344", "hours": "24×7 Rapid Support"},
        {"label": "Medical Emergency / Ambulance", "number": "108", "hours": "24×7 Dispatch"},
        {"label": "UNESCO Heritage Info Desk", "number": "0141-5110598", "hours": "09:30 AM – 06:00 PM"},
    ],
    "faqs": [
        {
            "q": "Can I visit Amber Fort, Hawa Mahal, and City Palace in a single day?",
            "a": "Yes—start at Amber Fort at 8:00 AM, swing past Jal Mahal by 11:30 AM, lunch near the old city, and explore City Palace, Jantar Mantar, and Hawa Mahal in the afternoon."
        },
        {
            "q": "Is the Composite Heritage Ticket worth buying?",
            "a": "Definitely. If you plan to visit at least three state monuments (Amber, Hawa Mahal, Jantar Mantar, Nahargarh, Albert Hall), it saves ~35% and skips individual booth lines."
        },
        {
            "q": "What should I wear when visiting temples, forts, and craft workshops?",
            "a": "Lightweight breathable cottons, comfortable walking shoes, and a scarf to cover shoulders at sacred shrines. Avoid delicate sandals on steep fort ramps."
        },
        {
            "q": "Are local bazaars open on Sundays?",
            "a": "Many wholesale jewelry and textile ateliers inside Johari Bazaar close on Sundays, though major monuments, museums, cafes, and tourist markets operate normally."
        },
    ]
}
