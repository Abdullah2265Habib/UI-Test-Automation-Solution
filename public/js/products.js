/**
 * NovaStore - Products Catalog & Search Filtering
 */
(function() {
  'use strict';

  // Comprehensive Product Dataset for Automation Scenarios
  const PRODUCTS_DATA = [
    {
      id: 1,
      title: 'AeroSound Pro ANC Headphones',
      category: 'Electronics',
      price: 199.99,
      oldPrice: 249.99,
      rating: 4.8,
      reviewsCount: 320,
      inStock: true,
      freeShipping: true,
      badge: 'Best Seller',
      icon: '🎧',
      description: 'Active noise cancelling wireless headphones with 40-hour battery life and spatial audio immersion.'
    },
    {
      id: 2,
      title: 'Quantum Mechanical Keyboard',
      category: 'Electronics',
      price: 129.50,
      oldPrice: null,
      rating: 4.9,
      reviewsCount: 154,
      inStock: true,
      freeShipping: true,
      badge: 'Staff Pick',
      icon: '⌨️',
      description: 'Hot-swappable RGB mechanical gaming keyboard with custom lubricated switches and PBT keycaps.'
    },
    {
      id: 3,
      title: 'Ergonomic Mesh Office Chair',
      category: 'Home & Living',
      price: 289.00,
      oldPrice: 349.00,
      rating: 4.6,
      reviewsCount: 88,
      inStock: true,
      freeShipping: true,
      badge: 'Ergonomic',
      icon: '🪑',
      description: 'Breathable high-back lumbar support chair with 3D adjustable armrests and tilt-lock mechanism.'
    },
    {
      id: 4,
      title: 'Titanium Smart Fitness Watch',
      category: 'Fitness',
      price: 219.99,
      oldPrice: 259.99,
      rating: 4.7,
      reviewsCount: 412,
      inStock: true,
      freeShipping: true,
      badge: 'Waterproof',
      icon: '⌚',
      description: 'Continuous heart rate tracking, GPS routes, sleep analysis, and 14-day battery reserve.'
    },
    {
      id: 5,
      title: 'Minimalist Canvas Daypack',
      category: 'Apparel',
      price: 64.99,
      oldPrice: 79.99,
      rating: 4.5,
      reviewsCount: 96,
      inStock: true,
      freeShipping: true,
      badge: 'Trending',
      icon: '🎒',
      description: 'Water-resistant coated canvas backpack with padded 16-inch laptop compartment and secret pocket.'
    },
    {
      id: 6,
      title: 'Ceramic Pour-Over Coffee Kit',
      category: 'Home & Living',
      price: 45.00,
      oldPrice: null,
      rating: 4.8,
      reviewsCount: 73,
      inStock: false, // Out of stock for testing
      freeShipping: false,
      badge: 'Sold Out',
      icon: '☕',
      description: 'Handcrafted ceramic dripper with thermal carafe and reusable stainless steel mesh filter.'
    },
    {
      id: 7,
      title: 'Performance Merino Wool Hoodie',
      category: 'Apparel',
      price: 110.00,
      oldPrice: 135.00,
      rating: 4.9,
      reviewsCount: 180,
      inStock: true,
      freeShipping: true,
      badge: 'Organic',
      icon: '🧥',
      description: 'Natural temperature regulating merino wool pullover suitable for travel, gym, and leisure.'
    },
    {
      id: 8,
      title: 'Smart LED Ambient Desk Lamp',
      category: 'Home & Living',
      price: 59.99,
      oldPrice: null,
      rating: 4.4,
      reviewsCount: 62,
      inStock: true,
      freeShipping: true,
      badge: 'Smart Home',
      icon: '💡',
      description: 'Touch-sensitive color temperature dimmer with wireless Qi phone charging base.'
    },
    {
      id: 9,
      title: 'Adjustable Dumbbells Set (50 lbs)',
      category: 'Fitness',
      price: 349.00,
      oldPrice: 399.00,
      rating: 4.9,
      reviewsCount: 220,
      inStock: true,
      freeShipping: false,
      badge: 'Heavy Duty',
      icon: '🏋️',
      description: 'Quick-dial weight selection from 5 to 50 lbs per dumbbell with compact storage cradle.'
    },
    {
      id: 10,
      title: 'Ultra-Compact 65W GaN Charger',
      category: 'Electronics',
      price: 38.50,
      oldPrice: 48.00,
      rating: 4.8,
      reviewsCount: 510,
      inStock: true,
      freeShipping: false,
      badge: 'Fast Charge',
      icon: '🔌',
      description: 'Dual USB-C and USB-A fast charger capable of powering laptops, phones, and tablets simultaneously.'
    }
  ];

  // ---- Authored product drawings (synthetic illustrations, one palette) ----
  const INK = '#2B2A28', INK2 = '#3D3C39', SHELL = '#ECEAE5', ALU = '#F7F6F3',
        MID = '#C9C5BC', SHADE = '#A8A39A', DIM = '#8E8A82', SIG = '#E0581F', LED = '#3E8E5A';

  const keyboardKeys = (() => {
    let keys = '';
    for (let r = 0; r < 4; r++) {
      for (let c = 0; c < 12; c++) {
        const isEnter = r === 2 && c === 11;
        keys += `<rect x="${22 + c * 13.6}" y="${58 + r * 12}" width="11" height="9.5" rx="2" fill="${isEnter ? SIG : (r === 0 ? MID : ALU)}" stroke="${INK}" stroke-width="1"/>`;
      }
    }
    keys += `<rect x="63" y="106" width="74" height="9.5" rx="2" fill="${ALU}" stroke="${INK}" stroke-width="1"/>`;
    return keys;
  })();

  const watchTicks = (() => {
    let t = '';
    for (let i = 0; i < 12; i++) {
      const a = (i / 12) * Math.PI * 2;
      const r1 = i % 3 === 0 ? 24 : 28, r2 = 32;
      t += `<line x1="${(100 + Math.sin(a) * r1).toFixed(1)}" y1="${(80 - Math.cos(a) * r1).toFixed(1)}" x2="${(100 + Math.sin(a) * r2).toFixed(1)}" y2="${(80 - Math.cos(a) * r2).toFixed(1)}" stroke="${INK}" stroke-width="${i % 3 === 0 ? 2.6 : 1.4}" stroke-linecap="round"/>`;
    }
    return t;
  })();

  const ART = {
    1: `<path d="M50 98V80a50 50 0 0 1 100 0v18" fill="none" stroke="${INK}" stroke-width="9" stroke-linecap="round"/>
        <path d="M58 76a42 42 0 0 1 84 0" fill="none" stroke="${DIM}" stroke-width="2"/>
        <rect x="28" y="86" width="42" height="60" rx="19" fill="${SHELL}" stroke="${INK}" stroke-width="3"/>
        <rect x="62" y="93" width="13" height="46" rx="6.5" fill="${INK}"/>
        <rect x="130" y="86" width="42" height="60" rx="19" fill="${SHELL}" stroke="${INK}" stroke-width="3"/>
        <rect x="125" y="93" width="13" height="46" rx="6.5" fill="${INK}"/>
        <circle cx="42" cy="104" r="1.6" fill="${DIM}"/><circle cx="48" cy="104" r="1.6" fill="${DIM}"/><circle cx="42" cy="110" r="1.6" fill="${DIM}"/><circle cx="48" cy="110" r="1.6" fill="${DIM}"/>
        <circle cx="49" cy="132" r="3.6" fill="${SIG}"/>`,
    2: `<rect x="14" y="112" width="172" height="10" rx="4" fill="${SHADE}"/>
        <rect x="14" y="50" width="172" height="68" rx="8" fill="${SHELL}" stroke="${INK}" stroke-width="3"/>
        ${keyboardKeys}
        <circle cx="174" cy="56" r="2.4" fill="${LED}"/>`,
    3: `<rect x="62" y="10" width="76" height="72" rx="20" fill="${INK2}"/>
        <g stroke="${DIM}" stroke-width="1" opacity="0.7">${Array.from({ length: 9 }, (_, i) => `<line x1="${70 + i * 7.5}" y1="16" x2="${70 + i * 7.5}" y2="76"/>`).join('')}</g>
        <rect x="62" y="10" width="76" height="72" rx="20" fill="none" stroke="${INK}" stroke-width="3"/>
        <path d="M56 70v18h16M144 70v18h-16" fill="none" stroke="${INK}" stroke-width="5" stroke-linecap="round"/>
        <rect x="52" y="86" width="96" height="17" rx="8.5" fill="${INK}"/>
        <rect x="96" y="103" width="8" height="28" fill="${DIM}"/>
        <path d="M100 132 56 146M100 132l44 14M100 132l-18 18M100 132l18 18" stroke="${INK}" stroke-width="5" stroke-linecap="round"/>
        <circle cx="56" cy="149" r="5" fill="${INK2}"/><circle cx="144" cy="149" r="5" fill="${INK2}"/><circle cx="82" cy="152" r="5" fill="${INK2}"/><circle cx="118" cy="152" r="5" fill="${INK2}"/>
        <circle cx="100" cy="94.5" r="2.4" fill="${SIG}"/>`,
    4: `<rect x="80" y="4" width="40" height="44" rx="6" fill="${INK2}"/>
        <rect x="80" y="112" width="40" height="44" rx="6" fill="${INK2}"/>
        <g fill="${DIM}"><rect x="96" y="12" width="8" height="3" rx="1.5"/><rect x="96" y="20" width="8" height="3" rx="1.5"/><rect x="96" y="137" width="8" height="3" rx="1.5"/><rect x="96" y="145" width="8" height="3" rx="1.5"/></g>
        <rect x="140" y="73" width="9" height="14" rx="3" fill="${MID}" stroke="${INK}" stroke-width="2"/>
        <circle cx="100" cy="80" r="42" fill="${MID}" stroke="${INK}" stroke-width="3.5"/>
        <circle cx="100" cy="80" r="35" fill="${ALU}"/>
        ${watchTicks}
        <line x1="100" y1="80" x2="100" y2="58" stroke="${INK}" stroke-width="3.4" stroke-linecap="round"/>
        <line x1="100" y1="80" x2="120" y2="90" stroke="${INK}" stroke-width="2.4" stroke-linecap="round"/>
        <line x1="100" y1="80" x2="84" y2="104" stroke="${SIG}" stroke-width="1.4" stroke-linecap="round"/>
        <circle cx="100" cy="80" r="3" fill="${SIG}"/>`,
    5: `<path d="M84 34c0-12 32-12 32 0" fill="none" stroke="${INK}" stroke-width="5" stroke-linecap="round"/>
        <rect x="52" y="30" width="96" height="122" rx="28" fill="${MID}" stroke="${INK}" stroke-width="3"/>
        <path d="M62 62h76" stroke="${INK2}" stroke-width="2" stroke-dasharray="4 3"/>
        <rect x="68" y="86" width="64" height="50" rx="12" fill="${SHADE}" stroke="${INK}" stroke-width="2.5"/>
        <path d="M76 98h48" stroke="${INK}" stroke-width="2"/>
        <rect x="118" y="94" width="5" height="11" rx="2" fill="${SIG}"/>
        <rect x="58" y="146" width="18" height="8" rx="3" fill="${INK}"/><rect x="124" y="146" width="18" height="8" rx="3" fill="${INK}"/>`,
    6: `<rect x="50" y="40" width="100" height="10" rx="4" fill="${SHELL}" stroke="${INK}" stroke-width="3"/>
        <path d="M58 50h84l-22 44H80Z" fill="${SHELL}" stroke="${INK}" stroke-width="3" stroke-linejoin="round"/>
        <path d="M72 62h56M78 74h44" stroke="${MID}" stroke-width="2"/>
        <path d="M62 152c-4-30 6-46 20-54h36c14 8 24 24 20 54Z" fill="${ALU}" stroke="${INK}" stroke-width="3" stroke-linejoin="round"/>
        <path d="M66 126c22 4 46 4 68 0 2 9 3 17 2 26H64c-1-9 0-17 2-26Z" fill="#5A3E2B"/>
        <path d="M62 152c-4-30 6-46 20-54h36c14 8 24 24 20 54Z" fill="none" stroke="${INK}" stroke-width="3" stroke-linejoin="round"/>
        <path d="M140 108c14 2 16 26 2 30" fill="none" stroke="${INK}" stroke-width="5" stroke-linecap="round"/>`,
    7: `<path d="M70 30q30-26 60 0l30 14q12 6 14 20l6 60-20 4-8-50-2 72H50l-2-72-8 50-20-4 6-60q2-14 14-20Z" fill="#4A4946" stroke="${INK}" stroke-width="3" stroke-linejoin="round"/>
        <path d="M76 32q24 34 48 0" fill="${INK}" stroke="${INK}" stroke-width="3" stroke-linejoin="round"/>
        <path d="M92 50l-2 30M108 50l2 30" stroke="${SHELL}" stroke-width="2.2" stroke-linecap="round"/>
        <circle cx="90" cy="82" r="2.6" fill="${SIG}"/><circle cx="110" cy="82" r="2.6" fill="${SIG}"/>
        <path d="M70 112h60l8 30H62Z" fill="none" stroke="${INK}" stroke-width="2"/>
        <path d="M50 142h100" stroke="${INK}" stroke-width="2"/>`,
    8: `<path d="M140 52 166 60 192 136H112Z" fill="#F2D9AE" opacity="0.55"/>
        <rect x="40" y="138" width="88" height="14" rx="7" fill="${SHELL}" stroke="${INK}" stroke-width="3"/>
        <circle cx="60" cy="145" r="2.6" fill="${SIG}"/><path d="M96 145h20" stroke="${MID}" stroke-width="2" stroke-linecap="round"/>
        <path d="M72 138 98 64l50-24" fill="none" stroke="${INK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
        <circle cx="98" cy="64" r="6" fill="${MID}" stroke="${INK}" stroke-width="2.5"/>
        <path d="M136 30 176 44 170 60 130 46Z" fill="${INK}" stroke="${INK}" stroke-width="3" stroke-linejoin="round"/>
        <path d="M134 50 168 61" stroke="#F2D9AE" stroke-width="3" stroke-linecap="round"/>`,
    9: `<rect x="22" y="120" width="156" height="22" rx="7" fill="${SHELL}" stroke="${INK}" stroke-width="3"/>
        <rect x="64" y="76" width="72" height="12" rx="5" fill="${DIM}" stroke="${INK}" stroke-width="2"/>
        <g stroke="${INK}" stroke-width="2.5">
          <rect x="26" y="58" width="11" height="48" rx="3" fill="${INK2}"/><rect x="38" y="50" width="11" height="64" rx="3" fill="${INK}"/><rect x="50" y="54" width="11" height="56" rx="3" fill="${INK2}"/>
          <rect x="139" y="54" width="11" height="56" rx="3" fill="${INK2}"/><rect x="151" y="50" width="11" height="64" rx="3" fill="${INK}"/><rect x="163" y="58" width="11" height="48" rx="3" fill="${INK2}"/>
        </g>
        <circle cx="100" cy="131" r="6" fill="${ALU}" stroke="${INK}" stroke-width="2"/><path d="M100 127v4" stroke="${SIG}" stroke-width="2.4" stroke-linecap="round"/>`,
    10: `<rect x="84" y="22" width="7" height="26" rx="2" fill="${DIM}" stroke="${INK}" stroke-width="2"/>
         <rect x="109" y="22" width="7" height="26" rx="2" fill="${DIM}" stroke="${INK}" stroke-width="2"/>
         <rect x="56" y="44" width="88" height="96" rx="16" fill="${ALU}" stroke="${INK}" stroke-width="3"/>
         <rect x="56" y="122" width="88" height="18" rx="9" fill="${MID}" opacity="0.6"/>
         <rect x="56" y="44" width="88" height="96" rx="16" fill="none" stroke="${INK}" stroke-width="3"/>
         <rect x="80" y="72" width="40" height="9" rx="4.5" fill="${INK}"/>
         <rect x="80" y="88" width="40" height="9" rx="4.5" fill="${INK}"/>
         <rect x="78" y="104" width="44" height="11" rx="2" fill="${INK}"/>
         <circle cx="100" cy="58" r="2.6" fill="${LED}"/>`
  };

  function artSVG(id, label) {
    const body = ART[id];
    if (!body) return '';
    const a11y = label ? `role="img" aria-label="${label}"` : 'aria-hidden="true"';
    return `<svg viewBox="0 0 200 160" xmlns="http://www.w3.org/2000/svg" ${a11y}>${body}</svg>`;
  }

  function modelNo(id) {
    return 'NS-' + String(id).padStart(2, '0');
  }

  function starIcon() {
    return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m12 3.5 2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/></svg>';
  }

  let modalBound = false;
  let lastFocused = null;

  window.NovaProducts = {
    getAll: function() {
      return PRODUCTS_DATA;
    },

    getById: function(id) {
      return PRODUCTS_DATA.find(p => p.id === Number(id));
    },

    // Product drawing by id (used by cart and checkout too)
    getArt: function(id, label) {
      return artSVG(Number(id), label);
    },

    getModelNo: modelNo,

    // Fill any [data-art] placeholders in static markup
    renderArtSlots: function(root) {
      (root || document).querySelectorAll('[data-art]').forEach(slot => {
        if (slot.dataset.artDone) return;
        slot.innerHTML = artSVG(Number(slot.getAttribute('data-art')), slot.getAttribute('data-art-label') || '');
        slot.dataset.artDone = '1';
      });
    },

    // Render Product Card HTML
    createProductCardHTML: function(product) {
      const formattedPrice = window.NovaApp.formatCurrency(product.price);
      const oldPriceHTML = product.oldPrice
        ? `<span class="old-price"><span class="sr-only">Was </span>${window.NovaApp.formatCurrency(product.oldPrice)}</span>`
        : '';
      const stockBadge = product.inStock
        ? `<span class="product-stock-status stock-in" data-testid="stock-status-${product.id}">In Stock</span>`
        : `<span class="product-stock-status stock-out" data-testid="stock-status-${product.id}">Out of Stock</span>`;
      const icon = window.NovaApp.icon;

      return `
        <article class="product-card" data-testid="product-card-${product.id}" data-id="${product.id}" data-category="${product.category}">
          <div class="product-plate">
            ${product.badge ? `<span class="product-card-badge" data-testid="badge-${product.id}">${product.badge}</span>` : ''}
            <div class="product-image-wrap" data-testid="product-image-${product.id}">
              ${artSVG(product.id, product.title)}
            </div>
            <span class="product-model" aria-hidden="true">${modelNo(product.id)}</span>
          </div>
          <div class="product-details">
            <div class="product-meta-row">
              <span class="product-category" data-testid="product-category-${product.id}">${product.category}</span>
              <div class="product-rating" data-testid="product-rating-${product.id}" aria-label="Rated ${product.rating} out of 5 from ${product.reviewsCount} reviews">
                <span class="stars">${starIcon()}</span> <strong>${product.rating}</strong>
                <span>(${product.reviewsCount})</span>
              </div>
            </div>
            <h3 class="product-title" data-testid="product-title-${product.id}">${product.title}</h3>

            <div class="product-price-row">
              <span class="product-price" data-testid="product-price-${product.id}">${formattedPrice}</span>
              ${oldPriceHTML}
              ${stockBadge}
            </div>

            <div class="product-actions">
              <button
                type="button"
                class="btn btn-primary btn-sm btn-add-cart"
                data-id="${product.id}"
                data-testid="btn-add-to-cart-${product.id}"
                ${!product.inStock ? 'disabled' : ''}
              >
                ${product.inStock ? `${icon('cart', 'icon-sm')} Add to Cart` : 'Sold Out'}
              </button>
              <button
                type="button"
                class="btn btn-outline btn-sm btn-quick-view"
                data-id="${product.id}"
                data-testid="btn-quick-view-${product.id}"
                title="Quick View"
                aria-label="Quick view: ${product.title}"
              >
                ${icon('eye', 'icon-sm')}
              </button>
            </div>
          </div>
        </article>
      `;
    },

    // Render Featured Products (e.g. for Home Page)
    renderFeaturedProducts: function(containerId) {
      const container = document.getElementById(containerId);
      if (!container) return;

      const featured = PRODUCTS_DATA.slice(0, 4);
      container.innerHTML = featured.map(p => this.createProductCardHTML(p)).join('');
      this.attachActionListeners(container);
    },

    // Attach Click Events for Add to Cart and Quick View
    attachActionListeners: function(container) {
      container.querySelectorAll('.btn-add-cart').forEach(btn => {
        btn.addEventListener('click', (e) => {
          e.stopPropagation();
          const id = Number(btn.getAttribute('data-id'));
          const product = this.getById(id);
          if (product && product.inStock && window.NovaCart) {
            window.NovaCart.addItem(product);
          }
        });
      });

      container.querySelectorAll('.btn-quick-view').forEach(btn => {
        btn.addEventListener('click', (e) => {
          e.stopPropagation();
          const id = Number(btn.getAttribute('data-id'));
          this.openQuickView(id);
        });
      });
    },

    // Modal close wiring (bound once per page)
    bindModal: function() {
      if (modalBound) return;
      const modal = document.getElementById('quickViewModal');
      const closeBtn = document.getElementById('btnCloseQuickView');
      if (!modal || !closeBtn) return;
      modalBound = true;

      const close = () => this.closeQuickView();
      closeBtn.addEventListener('click', close);
      modal.addEventListener('click', (e) => {
        if (e.target === modal) close();
      });
      document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && !modal.classList.contains('d-none')) close();
      });
    },

    closeQuickView: function() {
      const modal = document.getElementById('quickViewModal');
      if (!modal) return;
      modal.classList.add('d-none');
      if (lastFocused && document.body.contains(lastFocused)) lastFocused.focus();
    },

    // Open Quick View Modal
    openQuickView: function(id) {
      const product = this.getById(id);
      if (!product) return;

      const modal = document.getElementById('quickViewModal');
      const content = document.getElementById('quickViewContent');
      if (!modal || !content) return;
      this.bindModal();
      lastFocused = document.activeElement;

      const fmt = window.NovaApp.formatCurrency;
      content.innerHTML = `
        <div class="quick-view">
          <div class="quick-view-plate">
            ${artSVG(product.id, product.title)}
            <span class="product-model" aria-hidden="true">${modelNo(product.id)}</span>
          </div>
          <div class="quick-view-info">
            <span class="product-category">${product.category}</span>
            <h2 id="quickViewTitle">${product.title}</h2>
            <div class="qv-price">
              ${fmt(product.price)}
              ${product.oldPrice ? `<span class="old-price"><span class="sr-only">Was </span>${fmt(product.oldPrice)}</span>` : ''}
            </div>
            <p class="qv-desc">${product.description}</p>
            <table class="spec-table">
              <tbody>
                <tr><th scope="row">Model</th><td>${modelNo(product.id)}</td></tr>
                <tr><th scope="row">Rating</th><td>${product.rating} / 5.0 · ${product.reviewsCount} verified reviews</td></tr>
                <tr><th scope="row">Availability</th><td><span class="status-dot${product.inStock ? '' : ' off'}"></span>${product.inStock ? 'In stock' : 'Out of stock'}</td></tr>
                <tr><th scope="row">Shipping</th><td>${product.freeShipping ? 'Free delivery' : 'Standard rates'}</td></tr>
              </tbody>
            </table>
            <button
              type="button"
              class="btn btn-primary btn-block btn-lg modal-add-cart"
              data-id="${product.id}"
              data-testid="modal-btn-add-to-cart"
              ${!product.inStock ? 'disabled' : ''}
            >
              ${product.inStock ? `${window.NovaApp.icon('cart')} Add to Shopping Cart` : 'Currently Unavailable'}
            </button>
          </div>
        </div>
      `;

      modal.setAttribute('aria-labelledby', 'quickViewTitle');
      modal.classList.remove('d-none');
      const closeBtn = document.getElementById('btnCloseQuickView');
      if (closeBtn) closeBtn.focus();

      const modalAddBtn = content.querySelector('.modal-add-cart');
      if (modalAddBtn && product.inStock) {
        modalAddBtn.addEventListener('click', () => {
          if (window.NovaCart) window.NovaCart.addItem(product);
          this.closeQuickView();
        });
      }
    },

    // Catalog Page Controller
    initCatalogPage: function() {
      const grid = document.getElementById('catalogProductsGrid');
      const countEl = document.getElementById('productsCount');
      const emptyState = document.getElementById('noProductsFound');
      const searchInput = document.getElementById('catalogSearchInput');
      const searchBtn = document.getElementById('btnCatalogSearch');
      const categoryFilter = document.getElementById('categoryFilter');
      const priceRange = document.getElementById('priceMaxRange');
      const priceDisplay = document.getElementById('priceRangeDisplay');
      const inStockCheck = document.getElementById('filterInStock');
      const freeShipCheck = document.getElementById('filterFreeShipping');
      const sortSelect = document.getElementById('sortSelector');
      const resetBtn = document.getElementById('btnResetFilters');
      const clearSearchBtn = document.getElementById('btnClearSearch');

      // Check query params (e.g. ?search=AeroSound or ?category=Electronics)
      const urlParams = new URLSearchParams(window.location.search);
      if (urlParams.has('search') && searchInput) {
        searchInput.value = urlParams.get('search');
      }
      if (urlParams.has('category') && categoryFilter) {
        categoryFilter.value = urlParams.get('category');
      }

      // Filter and Render function
      const applyFiltersAndRender = () => {
        let results = [...PRODUCTS_DATA];

        // Search Keyword
        const query = searchInput ? searchInput.value.trim().toLowerCase() : '';
        if (query) {
          results = results.filter(p =>
            p.title.toLowerCase().includes(query) ||
            p.description.toLowerCase().includes(query) ||
            p.category.toLowerCase().includes(query)
          );
        }

        // Category
        const selectedCat = categoryFilter ? categoryFilter.value : 'all';
        if (selectedCat && selectedCat !== 'all') {
          results = results.filter(p => p.category === selectedCat);
        }

        // Max Price
        const maxPrice = priceRange ? Number(priceRange.value) : 1000;
        results = results.filter(p => p.price <= maxPrice);

        // In Stock
        if (inStockCheck && inStockCheck.checked) {
          results = results.filter(p => p.inStock);
        }

        // Free Shipping
        if (freeShipCheck && freeShipCheck.checked) {
          results = results.filter(p => p.freeShipping);
        }

        // Sorting
        const sortVal = sortSelect ? sortSelect.value : 'featured';
        if (sortVal === 'price-asc') {
          results.sort((a, b) => a.price - b.price);
        } else if (sortVal === 'price-desc') {
          results.sort((a, b) => b.price - a.price);
        } else if (sortVal === 'name-asc') {
          results.sort((a, b) => a.title.localeCompare(b.title));
        } else if (sortVal === 'name-desc') {
          results.sort((a, b) => b.title.localeCompare(a.title));
        } else if (sortVal === 'rating-desc') {
          results.sort((a, b) => b.rating - a.rating);
        }

        // Update count
        if (countEl) countEl.textContent = results.length;

        // Render Cards
        if (results.length === 0) {
          grid.innerHTML = '';
          emptyState.classList.remove('d-none');
        } else {
          emptyState.classList.add('d-none');
          grid.innerHTML = results.map(p => this.createProductCardHTML(p)).join('');
          this.attachActionListeners(grid);
        }
      };

      // Event Listeners
      if (searchInput) {
        searchInput.addEventListener('input', applyFiltersAndRender);
      }
      if (searchBtn) {
        searchBtn.addEventListener('click', applyFiltersAndRender);
      }
      if (categoryFilter) {
        categoryFilter.addEventListener('change', applyFiltersAndRender);
      }
      if (priceRange && priceDisplay) {
        priceRange.addEventListener('input', () => {
          priceDisplay.textContent = `$${priceRange.value}`;
          applyFiltersAndRender();
        });
      }
      if (inStockCheck) inStockCheck.addEventListener('change', applyFiltersAndRender);
      if (freeShipCheck) freeShipCheck.addEventListener('change', applyFiltersAndRender);
      if (sortSelect) sortSelect.addEventListener('change', applyFiltersAndRender);

      // Reset
      const resetAll = () => {
        if (searchInput) searchInput.value = '';
        if (categoryFilter) categoryFilter.value = 'all';
        if (priceRange) {
          priceRange.value = 1000;
          if (priceDisplay) priceDisplay.textContent = '$1000';
        }
        if (inStockCheck) inStockCheck.checked = false;
        if (freeShipCheck) freeShipCheck.checked = false;
        if (sortSelect) sortSelect.value = 'featured';
        applyFiltersAndRender();
      };

      if (resetBtn) resetBtn.addEventListener('click', resetAll);
      if (clearSearchBtn) clearSearchBtn.addEventListener('click', resetAll);

      // Modal close handlers
      this.bindModal();

      // Initial Render
      applyFiltersAndRender();
    }
  };

  document.addEventListener('DOMContentLoaded', () => {
    window.NovaProducts.renderArtSlots();
  });
})();
