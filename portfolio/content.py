"""
Structured content for RENANT N. MATILLANO's Personal Portfolio.
Preserves all provided personal information, biography, student life story,
hobbies, toolkit categories, and contact details.
"""

SITE = {
    "name": "RENANT N. MATILLANO",
    "display_name": "Renant N. Matillano",
    "first_name": "Renant",
    "monogram": "RM",
    "headline": "Student Portfolio · Design & Web Development",
    "focus": "Student portfolio",
    "email": "renantnaysay@gmail.com",
    "phone": "09811825635",
    "phone_intl": "+639811825635",
    "intro_greeting": "Hello! Welcome to my personal portfolio!",
    "intro_text": (
        "I'm RENANT N. MATILLANO, a student who enjoys learning new things and exploring "
        "different activities. I believe that every experience helps me grow, improve my "
        "skills, and become a better person. I am always open to learning, discovering new "
        "interests, and working toward my goals."
    ),
    "intro_statement": (
        "Every experience helps me grow, improve my skills, and become a better person—"
        "always open to learning, discovering new interests, and working toward my goals."
    ),
    "about_title": "My Life as a Student",
    "about_paragraphs": [
        (
            "I am a student who is focused on learning, improving, and reaching my goals. "
            "School helps me gain knowledge, develop my skills, and prepare for my future. "
            "I try to make the most of every opportunity to learn and become more confident "
            "in what I do."
        ),
        (
            "Being a student teaches me responsibility, patience, and time management. "
            "I know that learning takes effort, but I stay motivated to do my best and keep "
            "moving forward even when things are challenging."
        ),
        (
            "My goal is to finish my studies, continue learning, and build a good future "
            "for myself. I believe that hard work, determination, and a positive attitude "
            "can help me achieve my dreams."
        ),
    ],
    "hobbies_title": "Activities I Enjoy",
    "hobbies_intro": (
        "During my free time, I enjoy doing activities that keep me entertained, active, "
        "and relaxed. These hobbies allow me to have fun, explore my interests, and spend "
        "time doing things I love."
    ),
}

STUDENT_PILLARS = [
    {
        "num": "01",
        "label": "Academic Focus",
        "title": "Learning & Confidence",
        "text": (
            "Making the most of every opportunity at school to gain knowledge, develop "
            "practical skills, and grow more confident in what I do."
        ),
    },
    {
        "num": "02",
        "label": "Personal Discipline",
        "title": "Responsibility & Patience",
        "text": (
            "Practicing time management, patience, and resilience—staying motivated to "
            "do my best and move forward even when things are challenging."
        ),
    },
    {
        "num": "03",
        "label": "Future Vision",
        "title": "Determination & Goals",
        "text": (
            "Dedicated to finishing my studies, continuing to learn, and building a "
            "meaningful future through hard work and a positive attitude."
        ),
    },
]

FACTS = [
    {"label": "Name", "value": "RENANT N. MATILLANO"},
    {"label": "Focus", "value": "Student portfolio"},
    {"label": "Design Tools", "value": "Figma, Photoshop, Video Editing"},
    {"label": "Development", "value": "Django, JavaScript, HTML, CSS"},
    {"label": "Hobbies", "value": "Basketball, Badminton, Singing, Dancing"},
    {"label": "Ambition", "value": "Finish my studies & build a good future"},
]

HOBBIES = [
    {
        "id": "basketball",
        "num": "01",
        "name": "Basketball",
        "subtitle": "Teamwork & Court Energy",
        "tag": "Team Sport",
        "image": "site/img/hobby-basketball.jpg",
        "highlights": ["Teamwork", "Active Lifestyle", "Skill Building"],
        "text": (
            "I enjoy playing basketball because it is fun, keeps me active, and gives me "
            "a chance to improve my teamwork and skills."
        ),
    },
    {
        "id": "badminton",
        "num": "02",
        "name": "Badminton",
        "subtitle": "Focus & Coordination",
        "tag": "Agility & Precision",
        "image": "site/img/hobby-badminton.jpg",
        "highlights": ["Friendly Games", "Sharp Focus", "Coordination"],
        "text": (
            "Playing badminton is one of my favorite activities. It helps me stay active, "
            "enjoy friendly games, and practice focus and coordination."
        ),
    },
    {
        "id": "singing",
        "num": "03",
        "name": "Singing",
        "alt_title": "Singer",
        "subtitle": "Singer · Voice & Musical Expression",
        "tag": "Vocal & Music",
        "image": "site/img/hobby-singing.jpg",
        "highlights": ["Self-Expression", "Emotion", "Love for Music"],
        "text": (
            "I enjoy singing because it allows me to express myself, share my feelings, "
            "and enjoy music."
        ),
    },
    {
        "id": "dancing",
        "num": "04",
        "name": "Dancing",
        "subtitle": "Rhythm & Creative Movement",
        "tag": "Movement & Art",
        "image": "site/img/hobby-dancing.jpg",
        "highlights": ["Rhythm", "Staying Active", "Movement Expression"],
        "text": (
            "I enjoy dancing because it is fun, keeps me active, and helps me express "
            "myself through movement."
        ),
    },
]

PROJECTS = [
    {
        "num": "01",
        "name": "Personal Portfolio Website",
        "category": "development",
        "category_label": "Web Development",
        "role": "Django 5.0.4 · Full-Stack Build",
        "year": "2026",
        "image": "site/img/work-portfolio.svg",
        "summary": (
            "An editorial, responsive personal portfolio crafted with Python, Django 5.0.4, "
            "SQLite, semantic HTML5, modern CSS, and vanilla JavaScript."
        ),
        "text": (
            "Designed and built to showcase my life as a student, my hobbies, and my growing "
            "toolkit in design and web development. Features an art-directed hero portrait, "
            "interactive hobby showcase, categorized toolkit, and a Django + SQLite powered "
            "contact system."
        ),
        "tech": "Python, Django 5.0.4, SQLite, HTML, CSS, JavaScript",
        "live": "/",
    },
    {
        "num": "02",
        "name": "Editorial UI & Interface Studies",
        "category": "design",
        "category_label": "UI Design",
        "role": "Figma · Visual Systems & Wireframes",
        "year": "2026",
        "image": "site/img/work-ui-atelier.svg",
        "summary": (
            "Clean, soft-toned interface explorations in Figma focusing on typography hierarchy, "
            "asymmetrical layouts, and mobile-first responsiveness."
        ),
        "text": (
            "A collection of user interface layouts and responsive page concepts crafted in "
            "Figma. Explores harmonious blue palettes (#A7D8F0, #5B89B5, #172B4D), expressive "
            "Playfair Display headings paired with Poppins body copy, and balanced card grids."
        ),
        "tech": "Figma, UI Design, Typography, Responsive Grids",
        "live": "",
    },
    {
        "num": "03",
        "name": "Visual Graphics & Motion Edits",
        "category": "creative",
        "category_label": "Creative Media",
        "role": "Photoshop & Video Editing",
        "year": "2026",
        "image": "site/img/work-visual-motion.svg",
        "summary": (
            "Portrait retouching, visual compositions, and rhythmic short-form video edits "
            "inspired by music, sports, and student life."
        ),
        "text": (
            "Creative visual projects combining Adobe Photoshop image manipulation with "
            "timeline video editing. Includes clean portrait cutouts, color grading, "
            "visual posters, and beat-synced video highlights for school and personal projects."
        ),
        "tech": "Photoshop, Video Editing, Color Grading, Visual Storytelling",
        "live": "",
    },
]

TOOLKIT_CATEGORIES = [
    {
        "key": "design",
        "badge": "Creative Suite",
        "title": "Design",
        "subtitle": "Visual design, interface prototyping, photo manipulation, and motion editing.",
        "tools": [
            {
                "key": "figma",
                "name": "Figma",
                "role": "UI/UX & Interface Design",
                "description": "Wireframing, editorial page layouts, component systems, and interactive prototypes.",
            },
            {
                "key": "photoshop",
                "name": "Photoshop",
                "role": "Photo & Visual Graphics",
                "description": "Portrait retouching, clean background cutouts, color grading, and visual compositions.",
            },
            {
                "key": "video",
                "name": "Video Editing",
                "role": "Motion & Storytelling",
                "description": "Timeline editing, transitions, audio syncing, and visual pacing for creative videos.",
            },
        ],
    },
    {
        "key": "development",
        "badge": "Web Stack",
        "title": "Development",
        "subtitle": "Building clean, responsive, and database-driven web applications from back to front.",
        "tools": [
            {
                "key": "django",
                "name": "Django",
                "role": "Python Web Framework (5.0.4)",
                "description": "URL routing, views, templates, forms, CSRF security, and SQLite ORM persistence.",
            },
            {
                "key": "javascript",
                "name": "JavaScript",
                "role": "Interactive Frontend (ES6+)",
                "description": "DOM manipulation, smooth scroll spy, modal dialogs, filtering, and async fetch forms.",
            },
            {
                "key": "html",
                "name": "HTML",
                "role": "Semantic Markup (HTML5)",
                "description": "Accessible document structure, landmarks, SEO metadata, and clean template hierarchy.",
            },
            {
                "key": "css",
                "name": "CSS",
                "role": "Editorial Styling & Grid (CSS3)",
                "description": "Custom properties, fluid typography, asymmetrical layouts, and responsive breakpoints.",
            },
        ],
    },
]
