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

  window.NovaProducts = {
    getAll: function() {
      return PRODUCTS_DATA;
    },

    getById: function(id) {
      return PRODUCTS_DATA.find(p => p.id === Number(id));
    },

    // Render Product Card HTML
    createProductCardHTML: function(product) {
      const formattedPrice = window.NovaApp.formatCurrency(product.price);
      const oldPriceHTML = product.oldPrice 
        ? `<span class="old-price" style="text-decoration:line-through;color:#94a3b8;font-size:0.9rem;margin-left:6px;">${window.NovaApp.formatCurrency(product.oldPrice)}</span>` 
        : '';
      const stockBadge = product.inStock 
        ? `<span class="product-stock-status stock-in" data-testid="stock-status-${product.id}">In Stock</span>` 
        : `<span class="product-stock-status stock-out" data-testid="stock-status-${product.id}">Out of Stock</span>`;

      return `
        <div class="product-card" data-testid="product-card-${product.id}" data-id="${product.id}" data-category="${product.category}">
          ${product.badge ? `<span class="product-card-badge" data-testid="badge-${product.id}">${product.badge}</span>` : ''}
          <div class="product-image-wrap" data-testid="product-image-${product.id}">
            ${product.icon}
          </div>
          <div class="product-details">
            <span class="product-category" data-testid="product-category-${product.id}">${product.category}</span>
            <h3 class="product-title" data-testid="product-title-${product.id}">${product.title}</h3>
            
            <div class="product-rating" data-testid="product-rating-${product.id}">
              <span class="stars">★</span> <span>${product.rating}</span> 
              <span>(${product.reviewsCount})</span>
            </div>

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
                ${!product.inStock ? 'disabled style="opacity:0.6;cursor:not-allowed;"' : ''}
              >
                ${product.inStock ? '🛒 Add to Cart' : 'Sold Out'}
              </button>
              <button 
                type="button" 
                class="btn btn-outline btn-sm btn-quick-view" 
                data-id="${product.id}" 
                data-testid="btn-quick-view-${product.id}"
                title="Quick View"
              >
                👁️ View
              </button>
            </div>
          </div>
        </div>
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

    // Open Quick View Modal
    openQuickView: function(id) {
      const product = this.getById(id);
      if (!product) return;

      const modal = document.getElementById('quickViewModal');
      const content = document.getElementById('quickViewContent');
      if (!modal || !content) return;

      content.innerHTML = `
        <div style="display:flex;gap:24px;align-items:center;">
          <div style="font-size:5rem;background:var(--gray-100);padding:24px;border-radius:var(--radius-md);">${product.icon}</div>
          <div>
            <span class="product-category">${product.category}</span>
            <h2 style="font-size:1.4rem;font-weight:800;margin-bottom:8px;">${product.title}</h2>
            <div class="product-rating" style="margin-bottom:12px;">
              <span class="stars">★</span> <strong>${product.rating} / 5.0</strong> (${product.reviewsCount} verified reviews)
            </div>
            <div style="font-size:1.5rem;font-weight:800;color:var(--primary);margin-bottom:14px;">
              ${window.NovaApp.formatCurrency(product.price)}
            </div>
            <p style="color:var(--gray-600);margin-bottom:20px;line-height:1.6;">${product.description}</p>
            <button 
              type="button" 
              class="btn btn-primary btn-block btn-lg modal-add-cart" 
              data-id="${product.id}" 
              data-testid="modal-btn-add-to-cart"
              ${!product.inStock ? 'disabled' : ''}
            >
              ${product.inStock ? 'Add to Shopping Cart' : 'Currently Unavailable'}
            </button>
          </div>
        </div>
      `;

      modal.classList.remove('d-none');

      const modalAddBtn = content.querySelector('.modal-add-cart');
      if (modalAddBtn && product.inStock) {
        modalAddBtn.addEventListener('click', () => {
          if (window.NovaCart) window.NovaCart.addItem(product);
          modal.classList.add('d-none');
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
      const modalCloseBtn = document.getElementById('btnCloseQuickView');
      const modal = document.getElementById('quickViewModal');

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
      if (modalCloseBtn && modal) {
        modalCloseBtn.addEventListener('click', () => modal.classList.add('d-none'));
        modal.addEventListener('click', (e) => {
          if (e.target === modal) modal.classList.add('d-none');
        });
      }

      // Initial Render
      applyFiltersAndRender();
    }
  };
})();
