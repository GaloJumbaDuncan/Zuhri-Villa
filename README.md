# Zuhri Villas website

A responsive, multipage static website. Open `index.html` directly in a browser, or serve this folder with any static web host.

## Project structure

- `css/` — shared, page-specific and logo responsive styles
- `js/` — navigation, WhatsApp enquiry form and small page behaviours
- `public/images/` — supplied villa offer artwork and logo
- `public/` — guest and policy PDFs
- Root HTML pages, favicon and `robots.txt`

## Pages

- `index.html` — homepage and current January–March 2027 offer
- `villa.html` — villa features and amenities
- `rates.html` — offer details and pricing notes
- `diani.html` — local area guide
- `booking.html` — enquiry form that opens WhatsApp with the guest's details
- `policy.html` — web summary of the supplied cancellation policy

The supplied guest booklet and cancellation policy PDF are in `public/`. The promotional flyer and Zuhri Villas logo are in `public/images/`; the logo is used in the site header/footer and as `favicon.png`. Update the listed WhatsApp number and email in the HTML and `js/script.js` if the contact details change.

## SEO notes

Each page has a unique search title and description plus Open Graph and Twitter text metadata. The homepage includes `LodgingBusiness` JSON-LD, and `robots.txt` permits crawling. When a production domain is selected, add canonical URLs and absolute social preview image URLs to each page, then create and submit a domain-based `sitemap.xml` in Google Search Console. Keep the phone, email and location consistent with the business's Google Business Profile.
