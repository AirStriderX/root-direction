from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer


OUT = Path(__file__).resolve().parent
INK = colors.HexColor("#18323D")
PURPLE = colors.HexColor("#7467E8")
MUTED = colors.HexColor("#607680")
LIGHT = colors.HexColor("#DDE5E8")
BODY = colors.HexColor("#263B43")

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    "Kicker", parent=styles["Normal"], fontName="Helvetica-Bold",
    fontSize=8, leading=10, textColor=PURPLE,
))
styles.add(ParagraphStyle(
    "TitleText", parent=styles["Title"], fontName="Helvetica-Bold",
    fontSize=21, leading=24, textColor=INK, spaceAfter=8,
))
styles.add(ParagraphStyle(
    "SectionText", parent=styles["Heading2"], fontName="Helvetica-Bold",
    fontSize=12, leading=15, textColor=INK, spaceBefore=10, spaceAfter=5,
))
styles.add(ParagraphStyle(
    "BodyTextPlain", parent=styles["BodyText"], fontName="Helvetica",
    fontSize=8.5, leading=13, textColor=BODY, spaceAfter=7,
))
styles.add(ParagraphStyle(
    "SmallTextPlain", parent=styles["BodyText"], fontName="Helvetica",
    fontSize=7.5, leading=11, textColor=BODY,
))


def p(text, style="BodyTextPlain"):
    return Paragraph(text, styles[style])


def heading(text):
    return p(text, "SectionText")


def on_page(canvas, doc):
    width, height = letter
    canvas.saveState()
    canvas.setStrokeColor(PURPLE)
    canvas.setLineWidth(1.1)
    canvas.line(doc.leftMargin, height - 0.52 * inch,
                width - doc.rightMargin, height - 0.52 * inch)
    canvas.setFont("Helvetica-Bold", 7)
    canvas.setFillColor(PURPLE)
    canvas.drawString(doc.leftMargin, height - 0.40 * inch, "ROOT DIRECTION")
    canvas.setFillColor(MUTED)
    canvas.drawRightString(width - doc.rightMargin, height - 0.40 * inch,
                           "TSA 2026-2027")
    canvas.setStrokeColor(LIGHT)
    canvas.setLineWidth(0.5)
    canvas.line(doc.leftMargin, 0.45 * inch,
                width - doc.rightMargin, 0.45 * inch)
    canvas.setFont("Helvetica", 7)
    canvas.setFillColor(MUTED)
    canvas.drawString(doc.leftMargin, 0.30 * inch,
                      "VeriMind / Real or Robot")
    canvas.drawRightString(width - doc.rightMargin, 0.30 * inch,
                           f"Page {doc.page}")
    canvas.restoreState()


def make_pdf(filename, title, subtitle, blocks):
    doc = SimpleDocTemplate(
        str(OUT / filename),
        pagesize=letter,
        rightMargin=0.62 * inch,
        leftMargin=0.62 * inch,
        topMargin=0.72 * inch,
        bottomMargin=0.62 * inch,
        title=title,
        author="Root Direction TSA Webmaster Team",
    )
    story = [
        Spacer(1, 0.05 * inch),
        p("TSA WEBMASTER 2026-2027", "Kicker"),
        p(title, "TitleText"),
        p(subtitle),
        Spacer(1, 0.10 * inch),
    ]
    story.extend(blocks)
    doc.build(story, onFirstPage=on_page, onLaterPages=on_page)


copyright_blocks = [
    heading("Project Copyright Statement"),
    p(
        "All custom code, interface text, illustrations, badges, practice questions, "
        "and interactive examples in Root Direction were created by the team for this "
        "project. No copyrighted photographs, audio, video, or third-party code are used."
    ),
    p(
        "Newsreader and IBM Plex Mono are loaded through Google Fonts under the SIL "
        "Open Font License 1.1."
    ),
    heading("Material-by-Material Record"),
    p("<b>Original HTML, CSS, and JavaScript</b><br/>"
      "Source or creator: Root Direction team. Permission: Created for this project. "
      "Used throughout all six site pages."),
    p("<b>Foundations badge SVG</b><br/>"
      "Source or creator: Team original vector art. Permission: Created for this project. "
      "Used in assets/badge-foundations.svg."),
    p("<b>Tools badge SVG</b><br/>"
      "Source or creator: Team original vector art. Permission: Created for this project. "
      "Used in assets/badge-tools.svg."),
    p("<b>Ethics badge SVG</b><br/>"
      "Source or creator: Team original vector art. Permission: Created for this project. "
      "Used in assets/badge-ethics.svg."),
    p("<b>Fake social post illustration</b><br/>"
      "Source or creator: Team original SVG illustration. Permission: Created for this project. "
      "Used in the Ethics synthetic-media lab."),
    p("<b>Voicemail script</b><br/>"
      "Source or creator: Team-written demonstration script. Permission: Created for this project. "
      "Read aloud by the browser Web Speech API on the Ethics page."),
    p("<b>Practice text and claim pairs</b><br/>"
      "Source or creator: Team-authored examples. Permission: Created for this project. "
      "Used in the Foundations, Tools, and Ethics labs."),
    p("<b>Newsreader typeface</b><br/>"
      "Source: Production Type through Google Fonts. License: SIL Open Font License 1.1."),
    p("<b>IBM Plex Mono typeface</b><br/>"
      "Source: IBM through Google Fonts. License: SIL Open Font License 1.1."),
    p("<b>Educational facts and citations</b><br/>"
      "Sources: Published works listed on the About page. Permission: Used for educational "
      "attribution and linked in the bibliography."),
    heading("Team Certification"),
    p("[ ] Every external source is listed in the Resources and AI Reflection document or About page."),
    p("[ ] No outside image, clip, article, or code block is reproduced without attribution."),
    p("[ ] Every AI-generated or team-generated example is labeled or clearly identified."),
    p("[ ] The team reviewed all links and original assets before submission."),
]
make_pdf(
    "TSA-Copyright-Checklist.pdf",
    "Student Copyright Checklist",
    "Root Direction | Arjun Manickam, Vibu, Nikhil, Sid, and Karthik",
    copyright_blocks,
)


resources_blocks = [
    heading("Tools and Resources Used"),
    p("<b>Visual Studio Code.</b> Used to write HTML, CSS, and JavaScript."),
    p("<b>Git and GitHub.</b> Used for version control, collaboration, and project history."),
    p("<b>GitHub Actions.</b> Used to automatically deploy the static site through GitHub Pages."),
    p("<b>Google Chrome and Microsoft Edge.</b> Used for desktop, mobile, and accessibility testing."),
    p("<b>Google Fonts.</b> Used to serve Newsreader and IBM Plex Mono under the SIL Open Font License 1.1."),
    p("<b>ChatGPT and generative AI.</b> Used for drafting support and technical brainstorming. "
      "The team reviewed, revised, tested, and documented all AI-assisted outputs."),
    heading("AI Use Reflection"),
    p("<b>How AI supported the project.</b> Team members used generative AI for editing project "
      "planning text, brainstorming user interactions, debugging code, and generating ideas for "
      "lesson examples. AI was not trusted as a fact-checking source."),
    p("<b>How we verified the work.</b> The team checked factual claims against published sources, "
      "tested every interactive in the browser, revised AI-suggested code, and created original "
      "badge and illustration assets."),
    p("<b>What we learned.</b> Generative AI is useful for rapid drafting, but it can invent citations, "
      "repeat bias, and produce code that needs human review. A reliable workflow requires prompting, "
      "inspection, testing, source verification, and final team approval."),
    heading("Selected Educational Sources"),
    p("1. Bender, E. M., Gebru, T., McMillan-Major, A., & Shmitchell, S. (2021). "
      "On the dangers of stochastic parrots."),
    p("2. Ji, Z., Lee, N., Frieske, R., Yu, T., Su, D., Xu, Y., Ishii, E., Bang, Y. J., "
      "Madotto, A., & Fung, P. (2023). Survey of hallucination in natural language generation."),
    p("3. Walters, W. H., & Wilder, E. I. (2023). Fabrication and errors in the bibliographic "
      "citations generated by ChatGPT."),
    p("4. Buolamwini, J., & Gebru, T. (2018). Gender Shades."),
    p("5. Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., "
      "Kaiser, L., & Polosukhin, I. (2017). Attention is all you need."),
    p("6. National Institute of Standards and Technology. (2023). "
      "Artificial Intelligence Risk Management Framework (AI RMF 1.0)."),
    p("7. Federal Trade Commission. (2023). Scammers use AI to enhance family emergency schemes."),
    p("8. World Wide Web Consortium. (2023). Web Content Accessibility Guidelines (WCAG) 2.2."),
    p("The complete bibliography, including direct links and APA 7-style citations, is published "
      "on the Root Direction About and TSA Docs page.", "SmallTextPlain"),
]
make_pdf(
    "TSA-Resources-and-AI-Reflection.pdf",
    "Resources and AI Reflection",
    "Tools used, outside sources, and the team's responsible-AI workflow",
    resources_blocks,
)


work_blocks = [
    heading("Chronological Work Record"),
    p("<b>November 21, 2026.</b> Arjun held the kickoff and completed repository setup, roles, "
      "and the GitHub Pages workflow. Vibu planned the gamification architecture. Nikhil outlined "
      "curriculum scope and sources. Sid defined the visual direction and asset plan. Estimated "
      "team participation: one hour per member."),
    p("<b>November 22, 2026.</b> Arjun built shared navigation and home dashboard structure. "
      "Vibu created localStorage progress and badge-state logic. Nikhil drafted the Foundations "
      "lesson and claim comparisons. Sid established the color palette, base CSS, and badge concepts."),
    p("<b>November 23, 2026.</b> Arjun and Vibu integrated the dashboard and tested live progress. "
      "Nikhil and Sid assembled Foundations content and visual styling. The first module was made "
      "playable during the library session."),
    p("<b>November 24, 2026.</b> Arjun created the Tools, Ethics, and Challenge page skeletons. "
      "Vibu coded prompt, citation, and artifact widgets. Nikhil wrote Tools and Ethics lesson copy "
      "and logged sources. Sid created diagrams and printable certificate styling."),
    p("<b>November 25, 2026.</b> All active members assembled Modules 2 and 3, integrated text and "
      "assets, and tested earning each badge in sequence."),
    p("<b>November 26, 2026.</b> The team integrated the Final Challenge, ran a prototype bug bash, "
      "and prepared Karthik's onboarding checklist."),
    p("<b>November 27, 2026.</b> Karthik cloned the repository and ran the first cross-device QA pass."),
    p("<b>November 28, 2026.</b> Sid and Karthik reviewed mobile layout, contrast, touch targets, "
      "and alt text. Arjun and Vibu tested progress persistence, demo mode, and animations."),
    p("<b>November 29, 2026.</b> The full team conducted peer testing with high-school students and "
      "updated UI copy based on observed hesitation."),
    p("<b>November 30, 2026.</b> Karthik and Nikhil finalized copyright review, the bibliography, "
      "Work Log, and Plan of Work."),
    p("<b>December 1, 2026.</b> Arjun and Karthik tested incognito, cross-device layouts, links, "
      "media, and browser console output before code freeze."),
    p("<b>December 2, 2026.</b> The full team completed submission review and semifinalist "
      "interview preparation."),
    heading("Repository Evidence"),
    p(
        "Primary GitHub evidence is recorded in the repository history. The main visible "
        "contribution history included AirStriderX and Replitgod; AirStriderX led the primary "
        "site implementation and Replitgod contributed uploaded project files."
    ),
    heading("Team Confirmation"),
    p("[ ] Arjun - project management and front-end architecture"),
    p("[ ] Vibu - interactive systems and gamification"),
    p("[ ] Nikhil - curriculum, examples, sources, and AI content"),
    p("[ ] Sid - UI/UX, CSS, SVG assets, and accessibility"),
    p("[ ] Karthik - QA, documentation, and compliance"),
]
make_pdf(
    "TSA-Work-Log.pdf",
    "TSA Work Log",
    "Chronological team record for the Root Direction project",
    work_blocks,
)


plan_blocks = [
    heading("Project Overview"),
    p("<b>Project:</b> Root Direction, a grades 9-12 interactive AI-literacy portal."),
    p("<b>Team:</b> Arjun - Project Manager and Lead Frontend; Vibu - Gamification; "
      "Nikhil - Curriculum; Sid - UI/UX; Karthik - QA and Compliance."),
    p("<b>Technology:</b> HTML5, CSS3, vanilla JavaScript, localStorage, and GitHub Pages."),
    heading("Day 1 - November 21: Kickoff and Setup"),
    p("Set up the repository, team roles, GitHub Pages, and project schedule."),
    heading("Day 2 - November 22: Core Dashboard and Theme"),
    p("Arjun, Sid, Vibu, and Nikhil created the home layout, base CSS, XP system, "
      "and Module 1 draft."),
    heading("Day 3 - November 23: Library Session 2"),
    p("The full team assembled Module 1 and performed the first live check."),
    heading("Day 4 - November 24: Modules 2 and 3"),
    p("Arjun, Vibu, Nikhil, and Sid built page skeletons, labs, diagrams, and print styling."),
    heading("Day 5 - November 25: Library Session 3"),
    p("The full team assembled Tools and Ethics and tested badge unlock sequences."),
    heading("Day 6 - November 26: Prototype Freeze"),
    p("The full team integrated the Final Challenge and ran a cross-browser bug bash."),
    heading("Day 7 - November 27: Karthik Returns"),
    p("Karthik completed onboarding and began QA and compliance documentation."),
    heading("Day 8 - November 28: Polish and Accessibility"),
    p("Sid, Karthik, Vibu, and Arjun completed mobile, contrast, persistence, and demo-mode checks."),
    heading("Day 9 - November 29: Peer Testing"),
    p("The full team ran high-school peer sessions and revised unclear interface copy."),
    heading("Day 10 - November 30: Documentation Lock-In"),
    p("Karthik and Nikhil finalized sources, the Work Log, copyright records, and this Plan of Work."),
    heading("Day 11 - December 1: Code Freeze and Verification"),
    p("Arjun and Karthik completed cross-device checks and browser console verification."),
    heading("Day 12 - December 2: Submission"),
    p("The full team submitted the live URL and completed mock interview preparation."),
    heading("File Ownership"),
    p("Arjun owns index.html, about.html, README.md, and shared navigation."),
    p("Vibu owns progress.js, interactives.js, and quiz.js."),
    p("Nikhil owns foundations.html, tools.html, and ethics.html."),
    p("Sid owns CSS and SVG assets."),
    p("Karthik owns docs, cross-browser QA, and TSA paperwork."),
    heading("Final Quality Gates"),
    p("[ ] Six pages load without 404 errors."),
    p("[ ] XP, badges, certificate, and Judge Demo Mode work after reload."),
    p("[ ] Desktop and 375px mobile layouts pass review."),
    p("[ ] Links, images, audio behavior, and browser console are verified."),
    p("[ ] Work Log, Copyright Checklist, Resources, and this Plan of Work are complete."),
]
make_pdf(
    "TSA-Plan-of-Work.pdf",
    "Plan of Work",
    "Twelve-day implementation and submission plan",
    plan_blocks,
)

print("Generated plain-text TSA documents:")
for pdf in sorted(OUT.glob("TSA-*.pdf")):
    print(pdf.name)
