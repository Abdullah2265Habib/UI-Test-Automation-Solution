/**
 * NovaStore - Global Application Core
 */
(function() {
  'use strict';

  window.NovaApp = {
    // Utility to format currency
    formatCurrency: function(amount) {
      return '$' + Number(amount || 0).toFixed(2);
    },

    // Show floating toast message
    showToast: function(message, type = 'info', duration = 3000) {
      const container = document.getElementById('toastContainer');
      if (!container) return;

      const toast = document.createElement('div');
      toast.className = `toast toast-${type}`;
      toast.setAttribute('data-testid', `toast-${type}`);
      
      const icon = type === 'success' ? '✅' : type === 'error' ? '❌' : 'ℹ️';
      toast.innerHTML = `<span>${icon}</span> <span>${message}</span>`;

      container.appendChild(toast);

      setTimeout(() => {
        toast.style.opacity = '0';
        toast.style.transform = 'translateY(10px)';
        setTimeout(() => toast.remove(), 300);
      }, duration);
    },

    // Initialize global handlers
    init: function() {
      // Newsletter subscription logic
      const newsletterForm = document.getElementById('newsletterForm');
      const newsletterEmail = document.getElementById('newsletterEmail');
      const newsletterMsg = document.getElementById('newsletterMessage');

      if (newsletterForm && newsletterEmail && newsletterMsg) {
        newsletterForm.addEventListener('submit', (e) => {
          e.preventDefault();
          const email = newsletterEmail.value.trim();

          if (!email || !email.includes('@') || !email.includes('.')) {
            newsletterMsg.className = 'feedback-msg error';
            newsletterMsg.textContent = 'Please provide a valid email address.';
            return;
          }

          newsletterMsg.className = 'feedback-msg success';
          newsletterMsg.textContent = '🎉 Successfully subscribed! Check your inbox for your 15% promo code.';
          newsletterEmail.value = '';
          window.NovaApp.showToast('Subscribed to newsletter!', 'success');
        });
      }
    }
  };

  document.addEventListener('DOMContentLoaded', () => {
    window.NovaApp.init();
  });
})();
