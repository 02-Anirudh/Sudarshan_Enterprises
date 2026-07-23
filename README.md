# Phoenix Enterprises — Website

A simple, static website for a granite business, ready to host on GitHub Pages.

## What's inside

```
index.html            The whole page (hero, collection, about, contact)
css/style.css          Styling
js/script.js            Renders the product cards, powers the search box
data/products.js         Product data: name, image, description, rate, origin
images/                  Product photos (currently placeholder textures — swap these)
products.xlsx            Price list (Excel) mirroring data/products.js, with photo previews
scripts/generate_images.py   Regenerates the placeholder images (optional)
scripts/generate_excel.py    Regenerates products.xlsx from its data (optional)
```

## Replacing the placeholder photos with your own

The 6 images in `/images` are auto-generated textures standing in for real photos.

1. Take/collect a photo for each granite type (JPG or PNG, roughly 900×700 or larger works well).
2. Save it into `/images` using the **same filename** already referenced, e.g. `images/black-galaxy.jpg`, or pick a new filename for a brand-new stone.
3. If it's a new stone (not just replacing a photo), add a matching entry in `data/products.js`:

```js
{
  name: "River White",
  image: "images/river-white.jpg",   // must match the file you added
  description: "Short description of the stone.",
  rate: 120,
  unit: "sq.ft",
  origin: "City, State",
},
```

4. Add the same product as a new row in `products.xlsx` (or re-run `scripts/generate_excel.py` after adding it to `scripts/generate_excel.py`'s `PRODUCTS` list) so your price list and the website stay in sync.

That's it — no build step. Just open `index.html` in a browser to preview.

## Editing business details

- Phone / WhatsApp, email and address are in the **Contact** section of `index.html`.
- The business name is set in the `<title>` and `.brand-text` in `index.html`.
- The WhatsApp number used by "Enquire Now" and every product's enquiry link is set once as `WHATSAPP_NUMBER` at the top of `js/script.js` (format: country code + number, no `+` or spaces, e.g. `918123514050`). It's also hardcoded in two places in `index.html` (hero button and the Contact section's "Chat on WhatsApp" link) — update those too if the number changes.
- Currency symbol is set at the top of `js/script.js`.

Current details: **Phoenix Enterprises**, Jigani, Bengaluru, India · Call/WhatsApp +91 81235 14050 · ananthalakkundi@gmail.com

## Hosting on GitHub Pages

1. Create a new GitHub repository (e.g. `granite-website`).
2. From this folder, initialize git and push:
   ```bash
   git init
   git add .
   git commit -m "Initial granite business website"
   git branch -M main
   git remote add origin https://github.com/<your-username>/<repo-name>.git
   git push -u origin main
   ```
3. On GitHub: go to **Settings → Pages**, set **Source** to `Deploy from a branch`, branch `main`, folder `/ (root)`, then **Save**.
4. Your site will be live at `https://<your-username>.github.io/<repo-name>/` within a minute or two.

## Regenerating placeholder assets (optional)

Requires Python with `Pillow` and `openpyxl` installed (`pip install pillow openpyxl`).

```bash
python scripts/generate_images.py   # rebuilds placeholder textures in /images
python scripts/generate_excel.py    # rebuilds products.xlsx
```
