document.getElementById("year").textContent = new Date().getFullYear();

const CURRENCY = "₹"; // ₹ — change if you sell outside India
const WHATSAPP_NUMBER = "918123514050"; // country code + number, no + or spaces

const grid = document.getElementById("productGrid");
const noResults = document.getElementById("noResults");
const searchInput = document.getElementById("searchInput");

function productCard(p) {
  const rate = `${CURRENCY}${p.rate}/${p.unit}`;
  const message = `Hi I want enquire about ${p.name}`;
  const waHref = `https://wa.me/${WHATSAPP_NUMBER}?text=${encodeURIComponent(message)}`;

  return `
    <article class="product-card">
      <div class="product-media">
        <img src="${p.image}" alt="${p.name} granite slab" loading="lazy" />
        <span class="product-rate">${rate}</span>
      </div>
      <div class="product-body">
        <p class="product-origin">${p.origin || ""}</p>
        <h3>${p.name}</h3>
        <p class="product-desc">${p.description}</p>
        <div class="product-actions">
          <a href="${waHref}" target="_blank" rel="noopener">Enquire about ${p.name} →</a>
        </div>
      </div>
    </article>
  `;
}

function render(list) {
  grid.innerHTML = list.map(productCard).join("");
  noResults.hidden = list.length !== 0;
}

render(GRANITE_PRODUCTS);

searchInput.addEventListener("input", (e) => {
  const q = e.target.value.trim().toLowerCase();
  const filtered = GRANITE_PRODUCTS.filter((p) =>
    p.name.toLowerCase().includes(q) || (p.description || "").toLowerCase().includes(q)
  );
  render(filtered);
});

// Mobile nav toggle
const navToggle = document.getElementById("navToggle");
const siteNav = document.getElementById("siteNav");

navToggle.addEventListener("click", () => {
  const isOpen = siteNav.classList.toggle("open");
  navToggle.classList.toggle("open", isOpen);
  navToggle.setAttribute("aria-expanded", String(isOpen));
});

siteNav.querySelectorAll("a").forEach((link) => {
  link.addEventListener("click", () => {
    siteNav.classList.remove("open");
    navToggle.classList.remove("open");
    navToggle.setAttribute("aria-expanded", "false");
  });
});
