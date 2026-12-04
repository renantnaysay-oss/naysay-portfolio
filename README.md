# RENANT N. MATILLANO — Personal Portfolio Website

An editorial, responsive personal portfolio website built for **RENANT N. MATILLANO** using **Python, Django 5.0.4, SQLite, HTML5, CSS3, and vanilla JavaScript**.

## Visual Direction & Design System
- **Aesthetic**: Soft, sophisticated, minimalist editorial portfolio inspired by `https://rence23.pythonanywhere.com/`.
- **Color Palette**:
  - Sky Blue: `#A7D8F0`
  - Muted Blue: `#5B89B5`
  - Deep Navy: `#172B4D`
  - Clean white (`#FFFFFF`, `#F8FBFE`) & soft tint (`#EEF6FC`) backgrounds.
- **Typography**:
  - Headings: `Playfair Display`
  - Body & UI: `Poppins`

## Sections
1. **Home / Hero & Introduction** — Large cutout personal portrait in an editorial arch frame, introductory typography, personal statement, and `"View My Work"` / `"Get In Touch"` CTAs.
2. **About Me (`My Life as a Student`)** — Complete three-paragraph student narrative, three core student pillars, and an Owner Information Dossier card.
3. **My Hobbies (`Activities I Enjoy`)** — Four visually engaging image cards for **Basketball**, **Badminton**, **Singing (Singer)**, and **Dancing**, complete with custom editorial illustrations, hover transitions, and an interactive spotlight viewer.
4. **Work** — Curated projects filterable by category (`All Work`, `Development`, `UI Design`, `Creative Media`) with a detailed `<dialog>` case-study modal.
5. **Toolkit** — Categorized into **Design** (`Figma`, `Photoshop`, `Video Editing`) and **Development** (`Django`, `JavaScript`, `HTML`, `CSS`) with recognizable application logos.
6. **Contact** — Django 5.0.4 + SQLite powered contact form with async JSON submission, graceful POST fallback, honeypot spam protection, and one-click copy buttons for `09811825635` and `renantnaysay@gmail.com`.

## Running Locally

```bash
cd /Users/acemarkalbao/.gemini/antigravity/scratch/renant-portfolio
/Users/acemarkalbao/.gemini/antigravity/scratch/jaulana-portfolio/.venv/bin/python manage.py migrate
/Users/acemarkalbao/.gemini/antigravity/scratch/jaulana-portfolio/.venv/bin/python manage.py runserver
```
