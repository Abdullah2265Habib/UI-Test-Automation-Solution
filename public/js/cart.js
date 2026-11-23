/**
 * NovaStore - Shopping Cart Management
 */
(function() {
  'use strict';

  const STORAGE_KEY_CART = 'novastore_cart_items';
  const STORAGE_KEY_COUPON = 'novastore_applied_coupon';

  const VALID_COUPONS = {
    'SAVE10': { type: 'percent', value: 0.10, name: '10% Discount' },
    'TESTQA': { type: 'fixed', value: 25.00, name: '$25 QA Discount' }
  };

  window.NovaCart = {
    // Get Items
    getItems: function() {
      const stored = localStorage.getItem(STORAGE_KEY_CART);
      if (!stored) return [];
      try {
        return JSON.parse(stored);
      } catch (e) {
        return [];
      }
    },

    saveItems: function(items) {
      localStorage.setItem(STORAGE_KEY_CART, JSON.stringify(items));
      this.updateCartBadge();
    },

    getAppliedCoupon: function() {
      return localStorage.getItem(STORAGE_KEY_COUPON);
    },

    setAppliedCoupon: function(code) {
      if (code) {
        localStorage.setItem(STORAGE_KEY_COUPON, code.toUpperCase());
      } else {
        localStorage.removeItem(STORAGE_KEY_COUPON);
      }
    },

    // Total Count
    getTotalCount: function() {
      const items = this.getItems();
      return items.reduce((sum, item) => sum + item.quantity, 0);
    },

    // Add Item
    addItem: function(product, qty = 1) {
      const items = this.getItems();
      const existing = items.find(i => i.id === product.id);

      if (existing) {
        existing.quantity += qty;
      } else {
        items.push({
          id: product.id,
          title: product.title,
          price: product.price,
          category: product.category,
          icon: product.icon,
          quantity: qty
        });
      }

      this.saveItems(items);
      if (window.NovaApp) {
        window.NovaApp.showToast(`Added "${product.title}" to cart!`, 'success');
      }
    },

    // Update Quantity
    updateQuantity: function(productId, quantity) {
      let items = this.getItems();
      const item = items.find(i => i.id === Number(productId));

      if (item) {
        if (quantity <= 0) {
          items = items.filter(i => i.id !== Number(productId));
        } else {
          item.quantity = quantity;
        }
        this.saveItems(items);
        this.renderCartPage();
      }
    },

    // Remove Item
    removeItem: function(productId) {
      let items = this.getItems();
      const removed = items.find(i => i.id === Number(productId));
      items = items.filter(i => i.id !== Number(productId));
      this.saveItems(items);
      this.renderCartPage();

      if (removed && window.NovaApp) {
        window.NovaApp.showToast(`Removed "${removed.title}" from cart.`, 'info');
      }
    },

    // Clear All
    clearCart: function() {
      localStorage.removeItem(STORAGE_KEY_CART);
      localStorage.removeItem(STORAGE_KEY_COUPON);
      this.updateCartBadge();
      this.renderCartPage();
      if (window.NovaApp) {
        window.NovaApp.showToast('Shopping cart cleared.', 'info');
      }
    },

    // Update Badge
    updateCartBadge: function() {
      const badge = document.getElementById('cartCountBadge');
      if (badge) {
        badge.textContent = this.getTotalCount();
      }
    },

    // Calculate Totals
    calculateTotals: function() {
      const items = this.getItems();
      const subtotal = items.reduce((sum, item) => sum + (item.price * item.quantity), 0);
      
      // Standard Shipping is free over $50, else $10 if items exist
      const shipping = subtotal === 0 ? 0 : (subtotal >= 50 ? 0 : 10.00);
      
      // Tax: 10%
      const tax = subtotal * 0.10;

      // Coupon discount
      let discount = 0;
      let couponName = '';
      const couponCode = this.getAppliedCoupon();
      if (couponCode && VALID_COUPONS[couponCode]) {
        const coupon = VALID_COUPONS[couponCode];
        couponName = coupon.name;
        if (coupon.type === 'percent') {
          discount = subtotal * coupon.value;
        } else if (coupon.type === 'fixed') {
          discount = Math.min(subtotal, coupon.value);
        }
      }

      const total = Math.max(0, subtotal + shipping + tax - discount);

      return {
        subtotal,
        shipping,
        tax,
        discount,
        couponName,
        total
      };
    },

    // Render Cart Page Elements
    renderCartPage: function() {
      const emptyView = document.getElementById('emptyCartView');
      const activeView = document.getElementById('activeCartView');
      const itemsList = document.getElementById('cartItemsList');
      const clearBtn = document.getElementById('btnClearCart');

      if (!emptyView || !activeView || !itemsList) return;

      const items = this.getItems();
      const totals = this.calculateTotals();

      if (items.length === 0) {
        emptyView.classList.remove('d-none');
        activeView.classList.add('d-none');
        if (clearBtn) clearBtn.classList.add('d-none');
        return;
      }

      emptyView.classList.add('d-none');
      activeView.classList.remove('d-none');
      if (clearBtn) clearBtn.classList.remove('d-none');

      // Render Item Rows
      itemsList.innerHTML = items.map(item => {
        const itemTotal = item.price * item.quantity;
        const art = window.NovaProducts && window.NovaProducts.getArt ? window.NovaProducts.getArt(item.id) : '';
        const model = window.NovaProducts && window.NovaProducts.getModelNo ? window.NovaProducts.getModelNo(item.id) + ' · ' : '';
        return `
          <div class="cart-item-row" data-testid="cart-item-${item.id}">
            <div class="cart-item-info">
              <span class="cart-item-icon" aria-hidden="true">${art}</span>
              <div class="cart-item-details">
                <h4 data-testid="cart-item-title-${item.id}">${item.title}</h4>
                <span>${model}${item.category || 'Product'}</span>
              </div>
            </div>
            <div data-testid="cart-item-price-${item.id}">
              ${window.NovaApp.formatCurrency(item.price)}
            </div>
            <div class="cart-qty-ctrl">
              <button type="button" class="btn-qty-minus" data-id="${item.id}" data-testid="btn-decrease-qty-${item.id}" aria-label="Decrease quantity of ${item.title}">${window.NovaApp.icon('minus', 'icon-sm')}</button>
              <input type="text" readonly value="${item.quantity}" data-testid="input-qty-${item.id}" aria-label="Quantity of ${item.title}">
              <button type="button" class="btn-qty-plus" data-id="${item.id}" data-testid="btn-increase-qty-${item.id}" aria-label="Increase quantity of ${item.title}">${window.NovaApp.icon('plus', 'icon-sm')}</button>
            </div>
            <div data-testid="cart-item-subtotal-${item.id}">
              <strong>${window.NovaApp.formatCurrency(itemTotal)}</strong>
            </div>
            <div>
              <button type="button" class="btn-remove-item" data-id="${item.id}" data-testid="btn-remove-item-${item.id}" title="Remove item" aria-label="Remove ${item.title}">${window.NovaApp.icon('x')}</button>
            </div>
          </div>
        `;
      }).join('');

      // Wire Row Buttons
      itemsList.querySelectorAll('.btn-qty-minus').forEach(btn => {
        btn.addEventListener('click', () => {
          const id = Number(btn.getAttribute('data-id'));
          const current = items.find(i => i.id === id);
          if (current) this.updateQuantity(id, current.quantity - 1);
        });
      });

      itemsList.querySelectorAll('.btn-qty-plus').forEach(btn => {
        btn.addEventListener('click', () => {
          const id = Number(btn.getAttribute('data-id'));
          const current = items.find(i => i.id === id);
          if (current) this.updateQuantity(id, current.quantity + 1);
        });
      });

      itemsList.querySelectorAll('.btn-remove-item').forEach(btn => {
        btn.addEventListener('click', () => {
          const id = Number(btn.getAttribute('data-id'));
          this.removeItem(id);
        });
      });

      // Update Summary Numbers
      document.getElementById('cartSubtotal').textContent = window.NovaApp.formatCurrency(totals.subtotal);
      document.getElementById('cartShipping').textContent = totals.shipping === 0 ? 'FREE' : window.NovaApp.formatCurrency(totals.shipping);
      document.getElementById('cartTax').textContent = window.NovaApp.formatCurrency(totals.tax);
      document.getElementById('cartTotal').textContent = window.NovaApp.formatCurrency(totals.total);

      const discountRow = document.getElementById('discountRow');
      if (totals.discount > 0 && discountRow) {
        discountRow.classList.remove('d-none');
        document.getElementById('discountName').textContent = totals.couponName;
        document.getElementById('cartDiscount').textContent = `-${window.NovaApp.formatCurrency(totals.discount)}`;
      } else if (discountRow) {
        discountRow.classList.add('d-none');
      }

      // Coupon Form Wiring
      const couponInput = document.getElementById('couponInput');
      const applyBtn = document.getElementById('btnApplyCoupon');
      const couponMsg = document.getElementById('couponMessage');

      if (applyBtn && couponInput && couponMsg) {
        applyBtn.addEventListener('click', () => {
          const code = couponInput.value.trim().toUpperCase();
          if (!code) {
            couponMsg.className = 'feedback-msg error';
            couponMsg.textContent = 'Please enter a coupon code.';
            return;
          }

          if (VALID_COUPONS[code]) {
            this.setAppliedCoupon(code);
            couponMsg.className = 'feedback-msg success';
            couponMsg.textContent = `Coupon "${code}" applied!`;
            this.renderCartPage();
          } else {
            couponMsg.className = 'feedback-msg error';
            couponMsg.textContent = 'Invalid promo coupon code.';
          }
        });
      }

      // Clear Cart Button
      if (clearBtn) {
        clearBtn.onclick = () => {
          if (confirm('Are you sure you want to empty your cart?')) {
            this.clearCart();
          }
        };
      }
    }
  };

  document.addEventListener('DOMContentLoaded', () => {
    window.NovaCart.updateCartBadge();
  });
})();
