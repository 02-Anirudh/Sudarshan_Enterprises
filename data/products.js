/*
  Single source of truth for every granite product shown on the site.
  To add a new stone:
    1. Drop its photo in /images (e.g. images/river-white.jpg)
    2. Add a matching entry below — "image" must equal the filename you used
    3. Add the same name/description/rate as a row in products.xlsx (your price list)
*/
const GRANITE_PRODUCTS = [
  {
    name: "Black Galaxy",
    image: "images/black-galaxy.jpg",
    description: "Deep black granite flecked with golden crystals. A premium, high-contrast stone favoured for kitchen countertops and statement flooring.",
    rate: 185,
    unit: "sq.ft",
    origin: "Andhra Pradesh, India",
  },
  {
    name: "Kashmir White",
    image: "images/kashmir-white.jpg",
    description: "Elegant white base with fine black and burgundy speckles. Brightens interiors and pairs well with dark cabinetry.",
    rate: 140,
    unit: "sq.ft",
    origin: "Andhra Pradesh, India",
  },
  {
    name: "Tan Brown",
    image: "images/tan-brown.jpg",
    description: "Warm brown tones with black and burgundy grains. Durable and richly patterned — a popular choice for countertops and flooring.",
    rate: 110,
    unit: "sq.ft",
    origin: "Andhra Pradesh, India",
  },
  {
    name: "Steel Grey",
    image: "images/steel-grey.jpg",
    description: "Cool grey granite with a fine, even speckle. A versatile neutral that suits both modern and traditional spaces.",
    rate: 95,
    unit: "sq.ft",
    origin: "Karnataka, India",
  },
  {
    name: "Ivory Brown",
    image: "images/ivory-brown.jpg",
    description: "Soft ivory background with warm brown veining. Adds a subtle, natural texture to walls, floors and vanity tops.",
    rate: 105,
    unit: "sq.ft",
    origin: "Andhra Pradesh, India",
  },
  {
    name: "Colonial Gold",
    image: "images/colonial-gold.jpg",
    description: "Golden-beige stone with earthy brown flecks. Adds warmth to flooring, staircases and outdoor cladding.",
    rate: 90,
    unit: "sq.ft",
    origin: "Rajasthan, India",
  },
];
