/**
 * NovaStore - Authentication and Session Management
 */
(function() {
  'use strict';

  const STORAGE_KEY_AUTH = 'novastore_current_user';
  const STORAGE_KEY_USERS = 'novastore_registered_users';

  // Seed default demo test accounts
  const DEFAULT_USERS = [
    { username: 'testuser', email: 'testuser@example.com', password: 'Password123!', fullName: 'Standard Test User', locked: false },
    { username: 'admin', email: 'admin@novastore.com', password: 'AdminPass123!', fullName: 'System Administrator', locked: false },
    { username: 'locked_user', email: 'locked@example.com', password: 'Secret123!', fullName: 'Locked Out User', locked: true }
  ];

  window.NovaAuth = {
    // Retrieve registered users
    getUsers: function() {
      const stored = localStorage.getItem(STORAGE_KEY_USERS);
      if (!stored) {
        localStorage.setItem(STORAGE_KEY_USERS, JSON.stringify(DEFAULT_USERS));
        return DEFAULT_USERS;
      }
      try {
        return JSON.parse(stored);
      } catch (e) {
        return DEFAULT_USERS;
      }
    },

    // Get current logged-in user
    getCurrentUser: function() {
      const stored = localStorage.getItem(STORAGE_KEY_AUTH);
      if (!stored) return null;
      try {
        return JSON.parse(stored);
      } catch (e) {
        return null;
      }
    },

    // Login logic
    login: function(usernameOrEmail, password) {
      const users = this.getUsers();
      const user = users.find(u => 
        (u.username.toLowerCase() === usernameOrEmail.toLowerCase() || 
         u.email.toLowerCase() === usernameOrEmail.toLowerCase())
      );

      if (!user) {
        return { success: false, message: 'Invalid username or password.' };
      }

      if (user.password !== password) {
        return { success: false, message: 'Invalid username or password.' };
      }

      if (user.locked) {
        return { success: false, message: 'Sorry, this user account has been locked. Please contact support.' };
      }

      const sessionUser = {
        username: user.username,
        email: user.email,
        fullName: user.fullName
      };

      localStorage.setItem(STORAGE_KEY_AUTH, JSON.stringify(sessionUser));
      return { success: true, user: sessionUser };
    },

    // Register logic
    register: function(userData) {
      const users = this.getUsers();

      // Check if username/email already exists
      const exists = users.some(u => 
        u.email.toLowerCase() === userData.email.toLowerCase() || 
        u.username.toLowerCase() === userData.username.toLowerCase()
      );

      if (exists) {
        return { success: false, message: 'An account with this email or username already exists.' };
      }

      const newUser = {
        username: userData.username || userData.email.split('@')[0],
        email: userData.email,
        password: userData.password,
        fullName: userData.fullName,
        locked: false
      };

      users.push(newUser);
      localStorage.setItem(STORAGE_KEY_USERS, JSON.stringify(users));

      // Auto login
      const sessionUser = {
        username: newUser.username,
        email: newUser.email,
        fullName: newUser.fullName
      };
      localStorage.setItem(STORAGE_KEY_AUTH, JSON.stringify(sessionUser));

      return { success: true, user: sessionUser };
    },

    // Logout
    logout: function() {
      localStorage.removeItem(STORAGE_KEY_AUTH);
      window.location.reload();
    },

    // Update Header Status UI
    updateNavStatus: function() {
      const statusEl = document.getElementById('userAuthStatus');
      if (!statusEl) return;

      const user = this.getCurrentUser();
      if (user) {
        statusEl.innerHTML = `
          <div class="user-menu" data-testid="user-nav-menu">
            <span class="user-badge" data-testid="user-logged-in-name">${user.fullName || user.username}</span>
            <button type="button" class="btn btn-outline btn-sm" id="btnNavLogout" data-testid="btn-logout">Logout</button>
          </div>
        `;
        const logoutBtn = document.getElementById('btnNavLogout');
        if (logoutBtn) {
          logoutBtn.addEventListener('click', () => {
            this.logout();
          });
        }
      } else {
        statusEl.innerHTML = `
          <a href="/login.html" class="btn btn-outline" data-testid="nav-btn-login">Sign In</a>
        `;
      }
    },

    // Initialize Login Page Handlers
    initAuthPage: function() {
      const tabLogin = document.getElementById('tabLogin');
      const tabRegister = document.getElementById('tabRegister');
      const loginPanel = document.getElementById('loginPanel');
      const registerPanel = document.getElementById('registerPanel');
      const authAlert = document.getElementById('authAlert');

      // Tab switcher
      if (tabLogin && tabRegister) {
        tabLogin.addEventListener('click', () => {
          tabLogin.classList.add('active');
          tabRegister.classList.remove('active');
          tabLogin.setAttribute('aria-selected', 'true');
          tabRegister.setAttribute('aria-selected', 'false');
          loginPanel.classList.remove('d-none');
          registerPanel.classList.add('d-none');
          if (authAlert) authAlert.classList.add('d-none');
        });

        tabRegister.addEventListener('click', () => {
          tabRegister.classList.add('active');
          tabLogin.classList.remove('active');
          tabRegister.setAttribute('aria-selected', 'true');
          tabLogin.setAttribute('aria-selected', 'false');
          registerPanel.classList.remove('d-none');
          loginPanel.classList.add('d-none');
          if (authAlert) authAlert.classList.add('d-none');
        });
      }

      // Password visibility toggle
      const togglePwdBtn = document.getElementById('toggleLoginPassword');
      const loginPwdInput = document.getElementById('loginPassword');
      if (togglePwdBtn && loginPwdInput) {
        togglePwdBtn.addEventListener('click', () => {
          const type = loginPwdInput.getAttribute('type') === 'password' ? 'text' : 'password';
          loginPwdInput.setAttribute('type', type);
          togglePwdBtn.innerHTML = window.NovaApp.icon(type === 'password' ? 'eye' : 'eye-off');
          togglePwdBtn.setAttribute('aria-pressed', type === 'text' ? 'true' : 'false');
        });
      }

      // Autofill buttons for automation demo
      document.querySelectorAll('[data-fill]').forEach(btn => {
        btn.addEventListener('click', () => {
          const targetUser = btn.getAttribute('data-fill');
          const usernameInput = document.getElementById('loginUsername');
          const passwordInput = document.getElementById('loginPassword');
          if (!usernameInput || !passwordInput) return;

          if (targetUser === 'testuser') {
            usernameInput.value = 'testuser';
            passwordInput.value = 'Password123!';
          } else if (targetUser === 'admin') {
            usernameInput.value = 'admin';
            passwordInput.value = 'AdminPass123!';
          } else if (targetUser === 'locked_user') {
            usernameInput.value = 'locked_user';
            passwordInput.value = 'Secret123!';
          }
        });
      });

      // Login form submission
      const loginForm = document.getElementById('loginForm');
      if (loginForm) {
        loginForm.addEventListener('submit', (e) => {
          e.preventDefault();
          const usernameInput = document.getElementById('loginUsername');
          const passwordInput = document.getElementById('loginPassword');
          const userErr = document.getElementById('loginUsernameError');
          const passErr = document.getElementById('loginPasswordError');

          userErr.textContent = '';
          passErr.textContent = '';
          authAlert.className = 'alert d-none';

          const username = usernameInput.value.trim();
          const password = passwordInput.value;

          let hasError = false;
          if (!username) {
            userErr.textContent = 'Username or email is required.';
            hasError = true;
          }
          if (!password) {
            passErr.textContent = 'Password is required.';
            hasError = true;
          }

          if (hasError) return;

          const result = this.login(username, password);
          if (result.success) {
            authAlert.className = 'alert alert-success';
            authAlert.textContent = `Welcome back, ${result.user.fullName}! Redirecting to catalog...`;
            authAlert.classList.remove('d-none');
            setTimeout(() => {
              window.location.href = '/products.html';
            }, 1200);
          } else {
            authAlert.className = 'alert alert-danger';
            authAlert.textContent = result.message;
            authAlert.classList.remove('d-none');
          }
        });
      }

      // Registration form submission
      const regForm = document.getElementById('registerForm');
      if (regForm) {
        regForm.addEventListener('submit', (e) => {
          e.preventDefault();
          const name = document.getElementById('regFullName').value.trim();
          const email = document.getElementById('regEmail').value.trim();
          const password = document.getElementById('regPassword').value;
          const confirmPassword = document.getElementById('regConfirmPassword').value;
          const terms = document.getElementById('regTerms').checked;

          const nameErr = document.getElementById('regNameError');
          const emailErr = document.getElementById('regEmailError');
          const passErr = document.getElementById('regPasswordError');
          const confErr = document.getElementById('regConfirmPasswordError');
          const termsErr = document.getElementById('regTermsError');

          nameErr.textContent = '';
          emailErr.textContent = '';
          passErr.textContent = '';
          confErr.textContent = '';
          termsErr.textContent = '';
          authAlert.className = 'alert d-none';

          let hasError = false;

          if (!name) {
            nameErr.textContent = 'Full name is required.';
            hasError = true;
          }

          if (!email || !email.includes('@')) {
            emailErr.textContent = 'Please enter a valid email address.';
            hasError = true;
          }

          if (password.length < 8) {
            passErr.textContent = 'Password must be at least 8 characters long.';
            hasError = true;
          }

          if (password !== confirmPassword) {
            confErr.textContent = 'Passwords do not match.';
            hasError = true;
          }

          if (!terms) {
            termsErr.textContent = 'You must accept the Terms of Service.';
            hasError = true;
          }

          if (hasError) return;

          const result = this.register({
            fullName: name,
            email: email,
            username: email.split('@')[0],
            password: password
          });

          if (result.success) {
            authAlert.className = 'alert alert-success';
            authAlert.textContent = 'Account created successfully! Redirecting...';
            authAlert.classList.remove('d-none');
            setTimeout(() => {
              window.location.href = '/products.html';
            }, 1200);
          } else {
            authAlert.className = 'alert alert-danger';
            authAlert.textContent = result.message;
            authAlert.classList.remove('d-none');
          }
        });
      }
    }
  };

  document.addEventListener('DOMContentLoaded', () => {
    window.NovaAuth.updateNavStatus();
    if (document.getElementById('loginForm')) {
      window.NovaAuth.initAuthPage();
    }
  });
})();
