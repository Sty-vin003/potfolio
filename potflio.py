import re
from pathlib import Path

import streamlit as st
from PIL import Image

# ---------------------------------------------------------------- config
st.set_page_config(
    page_title="Macharia Steven Njoroge | Software Engineer",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

EMAIL = "stevenmacharia2003@gmail.com"
PHONE = "0758 844 476"
WHATSAPP = "https://wa.me/254758844476"
LINKEDIN = "https://www.linkedin.com/in/steven-nj-272615300"
GITHUB = "https://github.com/Sty-vin003"


def html(markup: str) -> None:
    """Render raw HTML (leading whitespace stripped so Markdown never treats it as a code block)."""
    st.markdown(re.sub(r"(?m)^\s+", "", markup), unsafe_allow_html=True)


def first_existing(*names):
    for name in names:
        if Path(name).exists():
            return Image.open(name)
    return None


def chips(items):
    return "".join(f"<span class='chip'>{i}</span>" for i in items)


# ---------------------------------------------------------------- styling
html("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500&display=swap');

:root {
    --bg: #0b0b0f;
    --surface: #14141b;
    --surface-2: #1b1b25;
    --border: #262633;
    --text: #ececf1;
    --muted: #9a9aab;
    --accent: #ff4d4d;
    --accent-2: #ff8a5c;
}

html, body, .stApp {
    background: radial-gradient(1200px 600px at 80% -10%, rgba(255,77,77,.12), transparent 60%), var(--bg);
    color: var(--text);
    font-family: 'Inter', 'Segoe UI', sans-serif;
}
.block-container { max-width: 1000px; padding-top: 2.5rem; padding-bottom: 4rem; }
header[data-testid="stHeader"] { background: transparent; }
#MainMenu, footer { visibility: hidden; }
html { scroll-behavior: smooth; }

/* sidebar */
[data-testid="stSidebar"] {
    background: var(--surface);
    border-right: 1px solid var(--border);
}
[data-testid="stSidebar"] img { border-radius: 50%; border: 3px solid var(--accent); }
.side-name { text-align:center; font-weight:700; font-size:1.1rem; margin:.6rem 0 .1rem; }
.side-role { text-align:center; color: var(--muted); font-size:.85rem; margin-bottom:1.4rem; }
.side-link {
    display:block; padding:.6rem .9rem; margin-bottom:.5rem;
    background: var(--surface-2); border:1px solid var(--border); border-radius:10px;
    color: var(--text) !important; text-decoration:none !important; font-size:.9rem;
    transition: border-color .2s, transform .2s;
}
.side-link:hover { border-color: var(--accent); transform: translateX(3px); }
.side-link small { display:block; color: var(--muted); font-size:.72rem; }

/* hero */
.eyebrow { font-family:'JetBrains Mono', monospace; color: var(--accent); font-size:.85rem; letter-spacing:.12em; text-transform:uppercase; }
.hero-name {
    font-size: clamp(2.2rem, 5vw, 3.6rem); font-weight: 800; line-height: 1.05; margin: .4rem 0 .6rem;
    background: linear-gradient(90deg, #fff 0%, #ffb3b3 60%, var(--accent) 100%);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
}
.hero-role { font-size: 1.15rem; color: var(--muted); font-weight: 500; margin-bottom: 1.2rem; }
.hero-summary { color: #c8c8d4; line-height: 1.75; font-size: 1.02rem; }
.btn-row { display:flex; flex-wrap:wrap; gap:.7rem; margin-top:1.5rem; }
.btn {
    padding:.7rem 1.3rem; border-radius:10px; font-weight:600; font-size:.92rem;
    text-decoration:none !important; transition: transform .2s, box-shadow .2s;
}
.btn-primary { background: linear-gradient(135deg, var(--accent), #d62f2f); color:#fff !important; box-shadow:0 6px 20px rgba(255,77,77,.25); }
.btn-ghost { border:1px solid var(--border); color: var(--text) !important; background: var(--surface); }
.btn:hover { transform: translateY(-2px); }

/* stats */
.stats { display:grid; grid-template-columns: repeat(auto-fit, minmax(150px,1fr)); gap:1rem; margin:2.2rem 0 0; }
.stat { background:var(--surface); border:1px solid var(--border); border-radius:14px; padding:1rem 1.2rem; }
.stat b { display:block; font-size:1.5rem; color: var(--accent); }
.stat span { color: var(--muted); font-size:.82rem; }

/* sections */
.section-title { display:flex; align-items:center; gap:.9rem; font-size:1.5rem; font-weight:700; margin:3.2rem 0 1.2rem; }
.section-title::after { content:''; flex:1; height:1px; background: linear-gradient(90deg, var(--border), transparent); }
.section-title i { font-style:normal; color:var(--accent); font-family:'JetBrains Mono', monospace; font-size:.95rem; }

.card {
    background: var(--surface); border:1px solid var(--border); border-radius:16px;
    padding:1.5rem 1.6rem; margin-bottom:1rem; transition: border-color .25s, transform .25s;
}
.card:hover { border-color: rgba(255,77,77,.6); transform: translateY(-3px); }
.card-top { display:flex; justify-content:space-between; flex-wrap:wrap; gap:.4rem 1rem; align-items:baseline; }
.card-title { font-size:1.1rem; font-weight:700; }
.card-title a { color: inherit; text-decoration:none; }
.card-title a:hover { color: var(--accent); }
.card-meta { color: var(--muted); font-size:.85rem; }
.card-sub { color: var(--accent-2); font-weight:600; font-size:.9rem; margin:.15rem 0 .8rem; }
.card ul { margin:.4rem 0 0; padding-left:1.2rem; color:#c8c8d4; line-height:1.7; font-size:.95rem; }
.card ul li { margin-bottom:.3rem; }
.card p { color:#c8c8d4; line-height:1.7; font-size:.95rem; margin:0; }

.chips { display:flex; flex-wrap:wrap; gap:.5rem; margin-top:.9rem; }
.chip {
    background: rgba(255,77,77,.1); border:1px solid rgba(255,77,77,.3); color:#ffb3b3;
    padding:.28rem .8rem; border-radius:999px; font-size:.8rem; font-weight:500;
}

.skills-grid { display:grid; grid-template-columns: repeat(auto-fit, minmax(280px,1fr)); gap:1rem; }
.skills-grid .card { margin-bottom:0; }
.skills-grid .card-title { font-size:.8rem; color:var(--muted); text-transform:uppercase; letter-spacing:.1em; margin-bottom:.2rem; }

.timeline { border-left:2px solid var(--border); padding-left:1.4rem; margin-left:.4rem; }
.timeline .card { position:relative; }
.timeline .card::before {
    content:''; position:absolute; left:calc(-1.4rem - 7px); top:1.7rem; width:12px; height:12px;
    background: var(--accent); border-radius:50%; box-shadow:0 0 0 4px var(--bg);
}

/* floating whatsapp */
.whatsapp-float {
    position:fixed; right:32px; bottom:32px; width:58px; height:58px; border-radius:50%;
    background:#25d366; display:flex; align-items:center; justify-content:center; z-index:1000;
    box-shadow:0 8px 24px rgba(0,0,0,.4); animation: pulse 2.4s infinite; transition: transform .2s;
}
.whatsapp-float:hover { transform: scale(1.1); }
@keyframes pulse {
    0% { box-shadow:0 0 0 0 rgba(37,211,102,.6); }
    70% { box-shadow:0 0 0 16px rgba(37,211,102,0); }
    100% { box-shadow:0 0 0 0 rgba(37,211,102,0); }
}

.footer { text-align:center; color:var(--muted); font-size:.85rem; margin-top:4rem; padding-top:1.5rem; border-top:1px solid var(--border); }
.footer a { color: var(--accent); text-decoration:none; margin:0 .6rem; }
</style>
""")

# ---------------------------------------------------------------- sidebar
with st.sidebar:
    photo = first_existing("profile.JPG", "profile.jpg", "profile.png")
    if photo:
        st.image(photo, use_container_width=True)
    html("""
    <div class='side-name'>Macharia Steven Njoroge</div>
    <div class='side-role'>Software Engineer</div>
    """)
    html(f"""
    <a class='side-link' href='mailto:{EMAIL}'><small>Email</small>{EMAIL}</a>
    <a class='side-link' href='tel:+254758844476'><small>Phone</small>{PHONE}</a>
    <a class='side-link' href='{LINKEDIN}' target='_blank'><small>LinkedIn</small>steven-nj-272615300</a>
    <a class='side-link' href='{GITHUB}' target='_blank'><small>GitHub</small>Sty-vin003</a>
    """)

# ---------------------------------------------------------------- hero
left, right = st.columns([3, 1.2], vertical_alignment="center")
with left:
    html(f"""
    <div class='eyebrow'>Hello, I'm</div>
    <div class='hero-name'>Macharia Steven Njoroge</div>
    <div class='hero-role'>Android Developer | Web Designer | Software Engineer | Tech Enthusiast</div>
    <div class='hero-summary'>
    Software Engineer with a Bachelor of Science in Software Engineering and practical experience
    building, maintaining and supporting web-based business systems and Android applications.
    Experienced with C#, ASP.NET Core MVC, JavaScript, PHP, Python, Kotlin, relational databases
    and REST APIs. I contribute to the development and deployment of organisational websites, ERP
    quality assurance, system documentation and user support, and I build a point-of-sale and
    business management platform with a focus on practical workflows, reliable data handling and
    usable interfaces.
    <br><br>
    A passionate software engineer with expertise in creating innovative digital experiences.
    Specialising in Android development, web design and data storytelling with a keen eye for
    aesthetics and functionality, committed to pushing the boundaries of technology and design.
    </div>
    <div class='btn-row'>
        <a class='btn btn-primary' href='mailto:{EMAIL}'>Get in touch</a>
        <a class='btn btn-ghost' href='{GITHUB}' target='_blank'>GitHub</a>
        <a class='btn btn-ghost' href='{LINKEDIN}' target='_blank'>LinkedIn</a>
    </div>
    """)
with right:
    hero_img = first_existing("top_right.png")
    if hero_img:
        st.image(hero_img, use_container_width=True)

html("""
<div class='stats'>
    <div class='stat'><b>BSc</b><span>Software Engineering, 2025</span></div>
    <div class='stat'><b>6+</b><span>Programming languages</span></div>
    <div class='stat'><b>Android · Web</b><span>Full-stack delivery</span></div>
</div>
""")

# ---------------------------------------------------------------- skills
skills = {
    "Programming": ["C#", "Kotlin", "Java", "JavaScript", "Python", "PHP"],
    "Web & Mobile": ["ASP.NET Core MVC", "Node.js", "Express", "Android SDK", "XML", "HTML5", "CSS3", "CSHTML"],
    "Databases & APIs": ["SQL Server", "MySQL", "PostgreSQL", "Firebase", "REST APIs"],
    "Tools & Platforms": ["Git", "GitHub", "Visual Studio", "VS Code", "Android Studio", "Render", "Google Play Console"],
    "Design & Data": ["Business Card Design", "Flyer Design", "Data Visualization", "Google Sheets Expert"],
    "Professional": ["Problem-solving", "Troubleshooting", "QA testing", "Technical documentation", "User support", "Collaboration", "Creativity", "Critical thinking", "Adaptability"],
}
cards = "".join(
    f"<div class='card'><div class='card-title'>{group}</div><div class='chips'>{chips(items)}</div></div>"
    for group, items in skills.items()
)
html(f"<div class='section-title'><i>01</i>Technical Skills</div><div class='skills-grid'>{cards}</div>")

# ---------------------------------------------------------------- experience
html("""
<div class='section-title'><i>02</i>Professional Experience</div>
<div class='timeline'>
    <div class='card'>
        <div class='card-top'>
            <div class='card-title'>Software Engineer</div>
            <div class='card-meta'>September 2025 – Present</div>
        </div>
        <div class='card-sub'>Wellness &amp; Therapy Centre · Nanyuki, Kenya</div>
        <ul>
            <li>Develop and maintain the organisation's website, supporting its digital presence and communication with clients.</li>
            <li>Contribute to the ongoing improvement of the BoSy ERP system through feature work, testing, troubleshooting and system support.</li>
            <li>Investigate software and database issues, help maintain internal systems, and support reliable day-to-day operations.</li>
            <li>Prepare clear user guides and technical documentation to support system adoption and end-user training.</li>
            <li>Collaborate with colleagues to identify operational needs, propose improvements and contribute to feature planning.</li>
        </ul>
    </div>
    <div class='card'>
        <div class='card-top'>
            <div class='card-title'>Software Engineering Intern</div>
            <div class='card-meta'>June 2025 – September 2025</div>
        </div>
        <div class='card-sub'>Wellness &amp; Therapy Centre · Nanyuki, Kenya</div>
        <ul>
            <li>Supported website development, ERP testing, documentation and general IT operations.</li>
            <li>Assisted with workstation software setup, hardware and software troubleshooting, and presentation/AV support for organisational events.</li>
        </ul>
    </div>
</div>
""")

# ---------------------------------------------------------------- projects
def project_card(p):
    title = f"<a href='{p['link']}' target='_blank'>{p['title']} ↗</a>" if p.get("link") else p["title"]
    desc = f"<p>{p['desc']}</p>" if p.get("desc") else ""
    items = "".join(f"<li>{x}</li>" for x in p.get("points", []))
    points = f"<ul>{items}</ul>" if items else ""
    tech = f"<div class='chips'>{chips(p['tech'])}</div>" if p.get("tech") else ""
    gained = ""
    if p.get("gained"):
        gained = f"<div class='card-meta' style='margin-top:.9rem'>Skills gained</div><div class='chips' style='margin-top:.4rem'>{chips(p['gained'])}</div>"
    visit = f"<a class='btn btn-primary' style='display:inline-block;margin-top:1rem' href='{p['link']}' target='_blank'>Visit live website</a>" if p.get("link") else ""
    return f"<div class='card'><div class='card-title'>{title}</div>{desc}{points}{tech}{gained}{visit}</div>"


client_projects = [
    {
        "title": "Therapy Centre Website",
        "desc": "A full-featured online website for a therapy centre, supporting its digital presence and communication with clients.",
        "tech": ["PHP", "PostgreSQL", "JavaScript", "APIs", "Mailer", "Git/GitHub"],
        "link": "https://kazimind.com"
    },
    {
        "title": "Consultancy Firm Website",
        "desc": "A polished, aesthetic website for a consultancy firm with all relevant content.",
        "tech": ["PHP", "JavaScript", "Mailer", "Git/GitHub"],
        "link": "https://bellwickllp.com",
    },
    {
        "title": "Personal Portfolio Website",
        "desc": "A second portfolio website for showcasing projects and skills.",
        "tech": ["Next.js", "React", "JavaScript", "CSS", "Vercel"],
        "link": "https://stevenmachariaportfolio.vercel.app/",
    },
]
html("<div class='section-title'><i>03</i>Real World Client Projects</div>"
     + "".join(project_card(p) for p in client_projects))

other_projects = [
    {
        "title": "DT ERP / Point-of-Sale System",
        "points": [
            "Designed and developed a business management and POS platform with sales, inventory, employee and role management, analytics and operational workflows.",
            "Worked on subscription-based web deployment and local/on-premise installation approaches for businesses.",
        ],
        "tech": ["C#", "ASP.NET Core MVC", "SQL Server"],
    },
    {
        "title": "Workout Tracker App",
        "desc": "A fitness tracking application for workout logging and progress tracking, with a user-friendly interface informed by Material Design.",
        "tech": ["Android", "Kotlin", "Firebase"],
        "gained": ["Database Management", "RecyclerView & Adapters", "Media Handling", "User Experience Design"],
    },
    {
        "title": "Drawing App",
        "desc": "An Android app for sketching and drawing with colour selection and the ability to save drawings to device storage.",
        "tech": ["Android", "Kotlin"],
        "gained": ["UI/UX Design", "Android Development", "Bitmap Processing", "Kotlin Programming"],
    },
    {
        "title": "Calculator App",
        "desc": "A functional Android calculator with advanced features and elegant design.",
        "tech": ["Android"],
        "gained": ["Android UI Development", "Event Handling", "Error Handling", "Mathematical Operations"],
    },
    {
        "title": "Digital Farmers",
        "desc": "An e-commerce platform for urban farming enthusiasts with inventory management.",
        "tech": ["Node.js"],
        "gained": ["Web Development", "Database Management", "Node.js"],
    },
    {
        "title": "Data Storytelling Platform",
        "desc": "An interactive platform for creating and sharing data stories with visualization tools.",
        "tech": ["Google Sheets API"],
        "gained": ["Data Visualization", "Storytelling", "Google Sheets API", "Dashboard Design"],
    },
]
html("<div class='section-title'><i>04</i>Project Showcase</div>"
     "<p style='color:var(--muted);margin-bottom:1rem'>Visit my "
     f"<a href='{GITHUB}' target='_blank' style='color:var(--accent)'>GitHub</a> to see these and more projects.</p>"
     + "".join(project_card(p) for p in other_projects))

# ---------------------------------------------------------------- design portfolio
design_files = [
    ("design1.jpg", "Business Card Design"),
    ("design2.jpg", "Business Card Design"),
    ("design3.jpg", "Marketing Material / Flyer"),
]
designs = [(first_existing(f), c) for f, c in design_files]
designs = [(img, c) for img, c in designs if img]
if designs:
    html("<div class='section-title'><i>05</i>Design Portfolio: Business Cards &amp; Flyers</div>")
    for col, (img, caption) in zip(st.columns(len(designs)), designs):
        with col:
            st.image(img, caption=caption, use_container_width=True)

# ---------------------------------------------------------------- data storytelling
stories = [first_existing(f) for f in ("students dashb.PNG", "story1.png")]
stories = [img for img in stories if img]
if stories:
    html("<div class='section-title'><i>06</i>Data Storytelling</div>"
         "<p style='color:var(--muted)'>Examples of my data visualization and storytelling work:</p>")
    for col, img in zip(st.columns(len(stories)), stories):
        with col:
            st.image(img, caption="Data Storytelling Example", use_container_width=True)

# ---------------------------------------------------------------- education
html("""
<div class='section-title'><i>07</i>Education &amp; Achievements</div>
<div class='card'>
    <div class='card-top'>
        <div class='card-title'>Bachelor of Science in Software Engineering</div>
        <div class='card-meta'>Graduated November 2025</div>
    </div>
    <div class='card-sub'>Zetech University · Ruiru, Kenya</div>
    <p>Second Class Lower Division</p>
</div>
<div class='card'>
    <div class='card-top'>
        <div class='card-title'>Kenya Certificate of Secondary Education (KCSE)</div>
        <div class='card-meta'>2018 – 2021</div>
    </div>
    <div class='card-sub'>Elburgon Secondary School</div>
    <p>Mean Grade: B</p>
</div>
<div class='card'>
    <div class='card-title'>PLP Software Development Program Participant</div>
    <div class='card-sub'>Certificate of Participation · PLP Hackathon</div>
    <p>Earned a certificate for outstanding participation and innovative solution development.</p>
</div>
<div class='card'>
    <div class='card-title'>Certification &amp; Additional Achievement</div>
    <ul>
        <li>Certificate of Participation – PLP Hackathon.</li>
        <li>Designed, built and continued improving a functional point-of-sale and business management system.</li>
    </ul>
</div>
""")

# ---------------------------------------------------------------- footer + floating WhatsApp
html(f"""
<a href="{WHATSAPP}" class="whatsapp-float" target="_blank" title="Chat on WhatsApp">
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 448 512" width="28" height="28" fill="white">
        <path d="M380.9 97.1C339 55.1 283.2 32 223.9 32c-122.4 0-222 99.6-222 222 0 39.1 10.2 77.3 29.6 111L0 480l117.7-30.9c32.4 17.7 68.9 27 106.1 27h.1c122.3 0 224.1-99.6 224.1-222 0-59.3-25.2-115-67.1-157zm-157 341.6c-33.2 0-65.7-8.9-94-25.7l-6.7-4-69.8 18.3L72 359.2l-4.4-7c-18.5-29.4-28.2-63.3-28.2-98.2 0-101.7 82.8-184.5 184.6-184.5 49.3 0 95.6 19.2 130.4 54.1 34.8 34.9 56.2 81.2 56.1 130.5 0 101.8-84.9 184.6-186.6 184.6zm101.2-138.2c-5.5-2.8-32.8-16.2-37.9-18-5.1-1.9-8.8-2.8-12.5 2.8-3.7 5.6-14.3 18-17.6 21.8-3.2 3.7-6.5 4.2-12 1.4-32.6-16.3-54-29.1-75.5-66-5.7-9.8 5.7-9.1 16.3-30.3 1.8-3.7.9-6.9-.5-9.7-1.4-2.8-12.5-30.1-17.1-41.2-4.5-10.8-9.1-9.3-12.5-9.5-3.2-.2-6.9-.2-10.6-.2-3.7 0-9.7 1.4-14.8 6.9-5.1 5.6-19.4 19-19.4 46.3 0 27.3 19.9 53.7 22.6 57.4 2.8 3.7 39.1 59.7 94.8 83.8 35.2 15.2 49 16.5 66.6 13.9 10.7-1.6 32.8-13.4 37.4-26.4 4.6-13 4.6-24.1 3.2-26.4-1.3-2.5-5-3.9-10.5-6.6z"/>
    </svg>
</a>
<div class='footer'>
    <p style='font-weight:600;color:var(--accent)'>LET'S CONNECT AND BUILD AMAZING THINGS TOGETHER! ⚡</p>
    <a href='{LINKEDIN}' target='_blank'>LinkedIn</a>
    <a href='{GITHUB}' target='_blank'>GitHub</a>
    <a href='mailto:{EMAIL}'>Email</a>
</div>
""")