/**
 * NovaStore - Checkout Flow and Validation
 */
(function() {
  'use strict';

  window.NovaCheckout = {
    initCheckoutPage: function() {
      const items = window.NovaCart ? window.NovaCart.getItems() : [];
      const formSection = document.getElementById('checkoutFormSection');
      const successScreen = document.getElementById('orderSuccessScreen');
      const itemsList = document.getElementById('checkoutItemsList');
      const checkoutForm = document.getElementById('checkoutForm');
      const errorAlert = document.getElementById('checkoutErrorAlert');

      // If cart is empty, redirect to cart page
      if (items.length === 0 && !sessionStorage.getItem('novastore_last_order')) {
        alert('Your shopping cart is empty! Please select products before checking out.');
        window.location.href = '/products.html';
        return;
      }

      // Render Order Summary in sidebar
      if (window.NovaCart) {
        const totals = window.NovaCart.calculateTotals();
        document.getElementById('coSubtotal').textContent = window.NovaApp.formatCurrency(totals.subtotal);
        document.getElementById('coShipping').textContent = totals.shipping === 0 ? 'FREE' : window.NovaApp.formatCurrency(totals.shipping);
        document.getElementById('coTax').textContent = window.NovaApp.formatCurrency(totals.tax);
        document.getElementById('coTotal').textContent = window.NovaApp.formatCurrency(totals.total);

        const discountRow = document.getElementById('coDiscountRow');
        if (totals.discount > 0 && discountRow) {
          discountRow.classList.remove('d-none');
          document.getElementById('coDiscount').textContent = `-${window.NovaApp.formatCurrency(totals.discount)}`;
        }

        if (itemsList) {
          itemsList.innerHTML = items.map(item => `
            <div class="checkout-preview-item" data-testid="checkout-item-${item.id}">
              <span class="co-thumb" aria-hidden="true">${window.NovaProducts && window.NovaProducts.getArt ? window.NovaProducts.getArt(item.id) : ''}</span>
              <div>
                <strong>${item.title}</strong>
                <span class="co-qty">Qty: ${item.quantity}</span>
              </div>
              <div>${window.NovaApp.formatCurrency(item.price * item.quantity)}</div>
            </div>
          `).join('');
        }
      }

      // Pre-fill user data if logged in
      if (window.NovaAuth) {
        const currentUser = window.NovaAuth.getCurrentUser();
        if (currentUser) {
          const emailInput = document.getElementById('shippingEmail');
          const firstNameInput = document.getElementById('shippingFirstName');
          if (emailInput && !emailInput.value) emailInput.value = currentUser.email || '';
          if (firstNameInput && !firstNameInput.value && currentUser.fullName) {
            const names = currentUser.fullName.split(' ');
            firstNameInput.value = names[0];
            const lastNameInput = document.getElementById('shippingLastName');
            if (lastNameInput && names[1]) lastNameInput.value = names.slice(1).join(' ');
          }
        }
      }

      // Payment method selection toggle
      const paymentMethods = document.querySelectorAll('input[name="paymentMethod"]');
      const cardFields = document.getElementById('creditCardFields');
      const paymentNote = document.getElementById('paymentInfoNote');

      paymentMethods.forEach(radio => {
        radio.addEventListener('change', () => {
          if (radio.value === 'card') {
            cardFields.classList.remove('d-none');
            paymentNote.classList.add('d-none');
          } else if (radio.value === 'paypal') {
            cardFields.classList.add('d-none');
            paymentNote.classList.remove('d-none');
            paymentNote.innerHTML = window.NovaApp.icon('info') + '<span>You will be redirected to the secure PayPal test gateway upon placing the order.</span>';
          } else if (radio.value === 'cod') {
            cardFields.classList.add('d-none');
            paymentNote.classList.remove('d-none');
            paymentNote.innerHTML = window.NovaApp.icon('cash') + '<span>Cash will be collected upon parcel delivery. Please prepare exact tender.</span>';
          }
        });
      });

      // Checkout Form Submission
      if (checkoutForm) {
        checkoutForm.addEventListener('submit', (e) => {
          e.preventDefault();
          let valid = true;

          // Clear field errors
          document.querySelectorAll('.field-error').forEach(el => el.textContent = '');
          errorAlert.classList.add('d-none');

          const firstName = document.getElementById('shippingFirstName').value.trim();
          const lastName = document.getElementById('shippingLastName').value.trim();
          const email = document.getElementById('shippingEmail').value.trim();
          const phone = document.getElementById('shippingPhone').value.trim();
          const address = document.getElementById('shippingAddress').value.trim();
          const city = document.getElementById('shippingCity').value.trim();
          const state = document.getElementById('shippingState').value.trim();
          const zip = document.getElementById('shippingZip').value.trim();
          const country = document.getElementById('shippingCountry').value;
          const method = document.querySelector('input[name="paymentMethod"]:checked').value;

          if (!firstName) {
            document.getElementById('errorFirstName').textContent = 'First name is required.';
            valid = false;
          }
          if (!lastName) {
            document.getElementById('errorLastName').textContent = 'Last name is required.';
            valid = false;
          }
          if (!email || !email.includes('@')) {
            document.getElementById('errorEmail').textContent = 'Valid email address is required.';
            valid = false;
          }
          if (!phone) {
            document.getElementById('errorPhone').textContent = 'Phone number is required.';
            valid = false;
          }
          if (!address) {
            document.getElementById('errorAddress').textContent = 'Street address is required.';
            valid = false;
          }
          if (!city) {
            document.getElementById('errorCity').textContent = 'City is required.';
            valid = false;
          }
          if (!state) {
            document.getElementById('errorState').textContent = 'State / Province is required.';
            valid = false;
          }
          if (!zip) {
            document.getElementById('errorZip').textContent = 'ZIP / Postal code is required.';
            valid = false;
          }

          // Card validation if card method chosen
          if (method === 'card') {
            const cardName = document.getElementById('cardName').value.trim();
            const cardNumber = document.getElementById('cardNumber').value.trim();
            const cardExpiry = document.getElementById('cardExpiry').value.trim();
            const cardCvv = document.getElementById('cardCvv').value.trim();

            if (!cardName) {
              document.getElementById('errorCardName').textContent = 'Name on card is required.';
              valid = false;
            }
            if (!cardNumber || cardNumber.replace(/\s+/g, '').length < 13) {
              document.getElementById('errorCardNumber').textContent = 'Enter a valid 16-digit card number.';
              valid = false;
            }
            if (!cardExpiry || !cardExpiry.includes('/')) {
              document.getElementById('errorCardExpiry').textContent = 'Expiry format MM/YY is required.';
              valid = false;
            }
            if (!cardCvv || cardCvv.length < 3) {
              document.getElementById('errorCardCvv').textContent = 'Valid 3-4 digit CVV is required.';
              valid = false;
            }
          }

          if (!valid) {
            errorAlert.textContent = 'Please fill out all mandatory shipping and payment fields.';
            errorAlert.classList.remove('d-none');
            return;
          }

          // Build Order Confirmation
          const totals = window.NovaCart.calculateTotals();
          const orderId = 'ORD-' + Math.floor(10000 + Math.random() * 90000);
          
          document.getElementById('confirmedOrderId').textContent = orderId;
          document.getElementById('confirmedCustomerName').textContent = `${firstName} ${lastName}`;
          document.getElementById('confirmedAddress').textContent = `${address}, ${city}, ${state} ${zip}, ${country}`;
          document.getElementById('confirmedPaymentMethod').textContent = 
            method === 'card' ? 'Credit / Debit Card' : method === 'paypal' ? 'PayPal Express' : 'Cash On Delivery';
          document.getElementById('confirmedOrderTotal').textContent = window.NovaApp.formatCurrency(totals.total);

          // Switch screen
          formSection.classList.add('d-none');
          successScreen.classList.remove('d-none');
          document.getElementById('stepIndicatorConfirm').classList.add('active');

          // Empty Cart
          window.NovaCart.clearCart();
          window.scrollTo({ top: 0, behavior: 'smooth' });

          if (window.NovaApp) {
            window.NovaApp.showToast(`Order #${orderId} confirmed!`, 'success', 5000);
          }
        });
      }
    }
  };
})();
