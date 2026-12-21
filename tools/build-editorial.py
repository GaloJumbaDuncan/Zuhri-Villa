from pathlib import Path
from html import escape
import re

ROOT = Path(__file__).resolve().parent.parent
def read(path):
    return (ROOT / path).read_text(encoding="utf-8")
def write(path, content):
    (ROOT / path).write_text(content, encoding="utf-8")

photos = [
    ("villa-angle", "Villa exterior from the garden", "Outdoors"),
    ("villa-exterior", "White balconies framed by palms", "Outdoors"),
    ("villa-wide", "A wider view of the villa", "Outdoors"),
    ("villa-front", "Front balconies above the garden", "Outdoors"),
    ("garden-wide", "Tropical grounds and villa", "Outdoors"),
    ("garden", "Garden lawn and pool building", "Outdoors"),
    ("entrance", "Zuhri Villas entrance gate", "Outdoors"),
    ("living-room", "Living room seating", "Living spaces"),
    ("dining-living", "Dining area beside the living space", "Living spaces"),
    ("dining-room", "Dining room interior", "Living spaces"),
    ("dining-table", "Set dining table", "Living spaces"),
    ("dining-detail", "Dining table detail", "Living spaces"),
    ("bedroom", "Bedroom interior", "Bedrooms"),
    ("bedroom-detail", "A closer look at the bedroom", "Bedrooms"),
    ("bedroom-balcony", "Bedroom with balcony access", "Bedrooms"),
    ("bedroom-view", "Bedroom overlooking the balcony", "Bedrooms"),
    ("rooftop-lounge", "Rooftop lounge seating", "Rooftop"),
    ("rooftop-terrace", "Rooftop terrace", "Rooftop"),
]
photo_map = {slug: alt for slug, alt, _ in photos}
def photo(slug, eager=False):
    alt = escape(photo_map[slug], quote=True)
    base = "public/images/villa/" + slug
    loading = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img src="{base}-960.jpg" srcset="{base}-480.jpg 480w, {base}-960.jpg 960w, {base}-1920.jpg 1920w" sizes="(max-width: 520px) 90vw, (max-width: 900px) 45vw, 33vw" alt="{alt}" {loading} width="960" height="640">'

nav_items = [("index.html","Home"),("villa.html","The villa"),("gallery.html","Gallery"),("rates.html","Rates & offers"),("diani.html","Discover Diani"),("journal.html","Journal")]
def navigation(page):
    links = []
    for path, label in nav_items:
        active = path == page or (path == "journal.html" and page.startswith("journal-"))
        attrs = ' class="active" aria-current="page"' if active else ""
        links.append(f'<a{attrs} href="{path}">{escape(label)}</a>')
    return '<nav class="main-nav" aria-label="Main navigation">' + "".join(links) + '<a class="nav-book" href="booking.html">Enquire <span>↗</span></a></nav>'

header = re.search(r'<header class="site-header">.*?</header>', read("index.html"), re.S).group()
footer = re.search(r'<footer class="site-footer">.*?</footer>', read("index.html"), re.S).group()
if 'href="faq.html"' not in footer:
    footer = footer.replace('<a href="policy.html">', '<a href="gallery.html">Gallery</a><a href="journal.html">Journal</a><a href="faq.html">FAQs</a><a href="policy.html">')
def page_header(page):
    return re.sub(r'<nav class="main-nav".*?</nav>', lambda _: navigation(page), header, flags=re.S)

def document(page, title, description, body, extra_script=""):
    title, description = escape(title, quote=True), escape(description, quote=True)
    return f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Zuhri Villas</title>
<meta name="description" content="{description}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Zuhri Villas">
<meta property="og:title" content="{title} | Zuhri Villas"><meta property="og:description" content="{description}">
<meta name="twitter:card" content="summary"><meta name="twitter:title" content="{title} | Zuhri Villas"><meta name="twitter:description" content="{description}">
<link rel="icon" href="favicon.png"><link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/styles.css"><link rel="stylesheet" href="css/pages.css"><link rel="stylesheet" href="css/logo.css"><link rel="stylesheet" href="css/photography.css">
<script src="js/script.js" defer></script>{extra_script}</head><body>
{page_header(page)}<main>{body}</main>{footer}</body></html>'''

def hero(kicker, title, intro):
    return f'<section class="editorial-hero"><p class="eyebrow">{kicker}</p><h1>{title}</h1><p>{intro}</p></section>'
def cta():
    return '<section class="simple-cta"><p class="eyebrow">PLAN YOUR STAY</p><h2>Come to <em>Zuhri Villas.</em></h2><a class="button button-dark" href="booking.html">Enquire about dates ↗</a></section>'

filters = ["All photos", "Outdoors", "Living spaces", "Bedrooms", "Rooftop"]
buttons = "".join(f'<button type="button" data-filter="{f}" aria-pressed="{str(i == 0).lower()}">{f}</button>' for i, f in enumerate(filters))
cards = "".join(f'<a class="gallery-card" data-category="{category}" href="public/images/villa/{slug}-1920.jpg">{photo(slug)}<span>{escape(alt)}</span></a>' for slug, alt, category in photos)
gallery = hero("THE PHOTO GALLERY", "A closer look.", "Explore the grounds, living spaces, bedrooms and rooftop at Zuhri Villas in Diani.")
gallery += f'<section class="editorial-body"><div class="gallery-filters" aria-label="Filter photos">{buttons}</div><div class="gallery-grid">{cards}</div></section>'
gallery += '<dialog class="gallery-dialog" aria-label="Photo viewer"><img alt=""><div class="dialog-controls"><button type="button" data-prev>← Previous</button><span aria-live="polite" data-caption></span><button type="button" data-next>Next →</button><button type="button" data-close>Close ×</button></div></dialog>'
write("gallery.html", document("gallery.html","Villa Photo Gallery","Browse photos of the Zuhri Villas grounds, bedrooms, living spaces and rooftop in Diani.", gallery + cta(), '<script src="js/gallery.js" defer></script>'))

articles = [
("choose-a-diani-villa", "How to choose a holiday villa in Diani", "Planning", "villa-angle", "A practical checklist for choosing a coastal home that suits your group.", '''
<p>Choosing a holiday home starts with the people travelling with you. A place that works beautifully for two may feel cramped for a group of ten. Before comparing photographs, agree on your dates, budget and the kind of time you want to spend together.</p>
<h2>Start with the sleeping arrangements</h2>
<p>Ask how many bedrooms and beds there are, who will share each room and whether anyone needs a particular layout. Confirm any stairs or accessibility requirements directly with the host. A maximum guest count alone cannot tell you whether the sleeping arrangements suit everyone.</p>
<h2>Look at the shared spaces</h2>
<p>Think about where your group will gather for meals and where someone can read quietly. Look through pictures of the living and dining areas, outdoor spaces and shade. If a pool matters to you, ask about its layout and supervision needs, especially when travelling with children.</p>
<h2>Compare the full stay</h2>
<p>Request a quote for the same dates and guest count from each host. Check what is included, any additional charges, payment timing and cancellation terms. Ask about transport plans and the location of the places you expect to visit most often.</p>
<h2>Consider Zuhri Villas</h2>
<p>Zuhri Villas offers a private five-bedroom villa for up to ten guests, with a swimming pool, shared living and dining spaces and a rooftop lounge. Browse the <a class="under-link" href="gallery.html">photo gallery</a> to see the spaces, then <a class="under-link" href="booking.html">enquire about your dates</a> and any requirements your group has.</p>'''),
("family-coastal-holiday", "Planning a relaxed family coastal holiday", "Family travel", "bedroom-balcony", "Make space for different routines when planning a family stay.", '''
<p>Family holidays work best when everyone has room to enjoy the day. A little planning can make the difference between a schedule that feels rushed and a stay with time for meals, rest and play.</p>
<h2>Agree on a gentle rhythm</h2>
<p>Start by asking each person what they most want from the trip. Choose a few shared activities and leave some mornings or afternoons open. If younger children or older relatives need regular rest, build that time into the day before arranging outings.</p>
<h2>Ask practical questions</h2>
<p>Confirm bed arrangements, stairs, bathroom access and the availability of any equipment you need. Ask how the pool area is arranged and make a supervision plan for children around water. Bring the essentials for your family and check local transport arrangements before arrival.</p>
<h2>Plan meals and outings</h2>
<p>Decide which meals you would like to share at the villa and which you would prefer to have out. Check dietary needs and opening times directly with venues. Allow extra time for getting everyone ready and keep an indoor option for days when plans change.</p>
<h2>Make the villa your base</h2>
<p>At Zuhri Villas, five bedrooms give a group space to settle in, while the living and dining areas provide places to reconnect. The private pool has children’s and adults’ sections. Ask the host about the layout before arrival and arrange adult supervision whenever children are near water. <a class="under-link" href="booking.html">Discuss your family’s needs</a> when enquiring.</p>'''),
("group-holiday-budget", "A simple budget for a group villa stay", "Group travel", "dining-table", "Work out the shared costs before everyone commits to a trip.", '''
<p>A shared villa can make a group trip easier to coordinate. The important first step is to agree on a spending range that everyone can manage, including the people who prefer to discuss their budget privately.</p>
<h2>Get the complete accommodation quote</h2>
<p>Send the host your dates and number of guests. Ask whether the quote covers the entire villa, which services are included and whether any additional charges apply. Read the payment schedule and cancellation terms before collecting money from the group.</p>
<h2>Separate shared and personal costs</h2>
<p>List accommodation, shared transfers, groceries and planned group activities separately. Leave room for individual meals, shopping and optional outings. Decide whether to split the villa equally or account for differences in room use, and agree on that approach before booking.</p>
<h2>Keep one clear record</h2>
<p>Choose one person to track payments and share a simple breakdown with the group. Set dates for contributions and keep receipts for shared expenses. Include a buffer for changes, and agree on how refunds or cancellations will be handled if someone can no longer travel.</p>
<h2>Enquire with your group in mind</h2>
<p>Zuhri Villas accommodates up to ten guests across five bedrooms. Its shared dining area offers a place to gather, and the private pool and rooftop lounge give the group options for time at the villa. <a class="under-link" href="rates.html">Review rates and offers</a> and request a quote for your dates before finalising the split.</p>'''),
("slow-days-in-diani", "Ideas for slow days in Diani", "Diani guide", "rooftop-lounge", "Build a flexible coastal itinerary with room for spontaneous moments.", '''
<p>A good coastal break can leave space between activities. Use these ideas as a starting point and check conditions, opening hours and transport with local providers before setting out.</p>
<h2>Begin with an easy morning</h2>
<p>Choose a morning to enjoy breakfast at your own pace. If you plan a beach visit, ask about access and local conditions, and carry water and sun protection. Check with local operators about tides and swimming conditions before making water activities part of the day.</p>
<h2>Make time for local food</h2>
<p>Set aside an unhurried meal at a local restaurant or explore a market with a local guide. Ask about ingredients if anyone has dietary restrictions. Leaving the afternoon flexible makes it easier to follow your interests while respecting the group’s energy.</p>
<h2>Keep excursions flexible</h2>
<p>If wildlife viewing or reef excursions interest you, research local operators and ask what is included, how long the outing takes and what happens if conditions change. Choose activities that suit everyone’s comfort and mobility. A quiet day back at the villa can be just as valuable as another excursion.</p>
<h2>Return to your own space</h2>
<p>Zuhri Villas offers a private pool and rooftop lounge alongside its shared living spaces. Plan a few evenings around the changing light upstairs, or gather for a meal indoors. Explore the <a class="under-link" href="diani.html">Diani guide</a> and <a class="under-link" href="booking.html">ask about availability</a> when your dates take shape.</p>'''),
]
article_cards = []
for slug, title, category, image, intro, body in articles:
    path = f"journal-{slug}.html"
    article_cards.append(f'<article class="journal-card">{photo(image)}<div><p class="eyebrow">{category}</p><h2><a href="{path}">{title}</a></h2><p>{intro}</p><a class="under-link" href="{path}">Read article ↗</a></div></article>')
    body_html = hero(f'<a href="journal.html">JOURNAL</a> / {category.upper()}', title, intro)
    body_html += f'<article class="article-body">{photo(image, True)}{body}<p><a class="under-link" href="journal.html">← Back to the journal</a></p></article>'
    write(path, document(path, title, intro, body_html + cta()))
journal = hero("THE ZUHRI JOURNAL", "Notes from the coast.", "Practical ideas for planning a Diani getaway, travelling together and making the most of your villa stay.")
journal += '<section class="editorial-body"><div class="journal-grid">' + "".join(article_cards) + '</div><p><a class="under-link" href="faq.html">Read the vacation FAQs ↗</a></p></section>'
write("journal.html", document("journal.html","Travel Journal","Read practical Diani vacation planning guides from Zuhri Villas.", journal + cta()))

faqs = [
("How do I choose the right vacation spot?", "Start with your group’s priorities, budget and available time. Compare travel time, the activities you want, accommodation options and any accessibility needs. Check the full cost and cancellation terms before deciding."),
("Why choose a private villa for a group?", "A villa can provide shared living and dining areas alongside separate bedrooms. It can suit groups who want time together and flexibility in their daily routines. Check the room layout and included services with the host."),
("How many guests can stay at Zuhri Villas?", "The villa has five bedrooms and accommodates up to ten guests. Share your group size when enquiring so the host can confirm the arrangements."),
("What amenities are available?", "The villa offers a private swimming pool with children’s and adults’ sections, a rooftop lounge, Wi-Fi, air conditioning, housekeeping and parking. Solar power is supported by a backup generator."),
("Is Zuhri Villas suitable for families?", "Families can use the shared living areas and private pool. Children need adult supervision around water. Contact the host about stairs, room arrangements or equipment you may need."),
("How close is the villa to the beach?", "Zuhri Villas is on Diani Beach Road in Galu, near Kinondo. Ask the host for current access and transport guidance for the beach you plan to visit."),
("How should I compare prices?", "Request a total quote for your dates and guest count. Confirm inclusions, possible extra charges, payment dates and cancellation terms. See the rates page for current offer information."),
("What are the check-in and check-out times?", "Check-in is from noon and check-out is at 11 am. Contact the host in advance if your travel schedule needs a different arrangement."),
("What if my plans change?", "Review the cancellation policy before paying and contact the host promptly if your plans change. The policy page links to the full policy document."),
("How do I enquire about availability?", "Use the enquiry form to share your arrival and departure dates, guest count and any questions. It prepares a WhatsApp message to send to Zuhri Villas. Your booking is confirmed only after arrangements are agreed with the host."),
]
faq = hero("VACATION PLANNING", "Frequently asked questions.", "Answers to common questions about choosing a holiday home and staying at Zuhri Villas.")
faq += '<section class="faq-list">' + "".join(f'<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>' for q,a in faqs)
faq += '<p><a class="under-link" href="rates.html">Rates & offers ↗</a> · <a class="under-link" href="policy.html">Cancellation policy ↗</a></p></section>'
write("faq.html", document("faq.html","Vacation FAQs","Answers to vacation planning and Zuhri Villas booking questions.", faq + cta()))

for path in ["index.html","villa.html","rates.html","diani.html","booking.html","policy.html"]:
    content = read(path)
    content = re.sub(r'<nav class="main-nav".*?</nav>', lambda _: navigation(path), content, flags=re.S)
    content = re.sub(r'<footer class="site-footer">.*?</footer>', lambda _: footer, content, flags=re.S)
    if 'href="css/photography.css"' not in content:
        content = content.replace('</head>', '<link rel="stylesheet" href="css/photography.css"></head>')
    write(path, content)
