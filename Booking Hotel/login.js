/* ===========================
   LOGIN PAGE — JavaScript
   KugaiWiln Hotel
=========================== */

document.addEventListener('DOMContentLoaded', () => {

    // ===========================
    // ELEMENTS
    // ===========================
    const tabLogin = document.getElementById('tabLogin');
    const tabRegister = document.getElementById('tabRegister');
    const tabIndicator = document.querySelector('.tab-indicator');
    const formsSlider = document.getElementById('formsSlider');
    const goRegister = document.getElementById('goRegister');
    const goLogin = document.getElementById('goLogin');

    // ===========================
    // SWITCH TO REGISTER
    // ===========================
    function showRegister() {
        formsSlider.classList.add('show-register');
        tabRegister.classList.add('active');
        tabLogin.classList.remove('active');
        tabIndicator.classList.add('right');
    }

    // ===========================
    // SWITCH TO LOGIN
    // ===========================
    function showLogin() {
        formsSlider.classList.remove('show-register');
        tabLogin.classList.add('active');
        tabRegister.classList.remove('active');
        tabIndicator.classList.remove('right');
    }

    // Tab buttons
    tabLogin.addEventListener('click', showLogin);
    tabRegister.addEventListener('click', showRegister);

    // Switch links inside forms
    goRegister.addEventListener('click', showRegister);
    goLogin.addEventListener('click', showLogin);

    // ===========================
    // PASSWORD TOGGLE
    // ===========================
    function setupEyeToggle(btnId, inputId) {
        const btn = document.getElementById(btnId);
        const input = document.getElementById(inputId);
        if (!btn || !input) return;

        btn.addEventListener('click', () => {
            const isText = input.type === 'text';
            input.type = isText ? 'password' : 'text';

            // Swap icon
            btn.innerHTML = isText
                ? `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" width="18" height="18">
                        <path d="M1 12S5 4 12 4s11 8 11 8-4 8-11 8S1 12 1 12z"/>
                        <circle cx="12" cy="12" r="3"/>
                   </svg>`
                : `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" width="18" height="18">
                        <path d="M17.94 17.94A10.07 10.07 0 0112 20c-7 0-11-8-11-8a18.45 18.45 0 015.06-5.94M9.9 4.24A9.12 9.12 0 0112 4c7 0 11 8 11 8a18.5 18.5 0 01-2.16 3.19m-6.72-1.07a3 3 0 11-4.24-4.24"/>
                        <line x1="1" y1="1" x2="23" y2="23"/>
                   </svg>`;
        });
    }

    setupEyeToggle('eyeLogin', 'loginPassword');
    setupEyeToggle('eyeReg', 'regPassword');

    // ===========================
    // VALIDATION HELPERS
    // ===========================
    function setError(inputId, errId, msg) {
        const input = document.getElementById(inputId);
        const err = document.getElementById(errId);
        if (input) input.classList.add('is-error');
        if (err) err.textContent = msg;
        return false;
    }

    function clearError(inputId, errId) {
        const input = document.getElementById(inputId);
        const err = document.getElementById(errId);
        if (input) input.classList.remove('is-error');
        if (err) err.textContent = '';
    }

    // Clear on focus
    ['loginEmail', 'loginPassword', 'regName', 'regEmail', 'regPhone', 'regPassword'].forEach(id => {
        const el = document.getElementById(id);
        if (!el) return;
        el.addEventListener('focus', () => {
            el.classList.remove('is-error');
            const err = el.closest('.field-group')?.querySelector('.field-error');
            if (err) err.textContent = '';
        });
    });

    const emailRx = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    // ===========================
    // LOGIN FORM SUBMIT
    // ===========================
    document.getElementById('loginFormEl').addEventListener('submit', (e) => {
        e.preventDefault();
        let valid = true;

        const email = document.getElementById('loginEmail').value.trim();
        const pass = document.getElementById('loginPassword').value;

        clearError('loginEmail', 'loginEmailErr');
        clearError('loginPassword', 'loginPassErr');

        if (!email) {
            valid = setError('loginEmail', 'loginEmailErr', 'Email wajib diisi');
        } else if (!emailRx.test(email)) {
            valid = setError('loginEmail', 'loginEmailErr', 'Format email tidak valid');
        }

        if (!pass) {
            valid = setError('loginPassword', 'loginPassErr', 'Password wajib diisi');
        } else if (pass.length < 6) {
            valid = setError('loginPassword', 'loginPassErr', 'Password minimal 6 karakter');
        }

        if (valid) {
            const btn = document.getElementById('loginSubmit');
            btn.innerHTML = `<svg class="spin" viewBox="0 0 24 24" fill="none" stroke="currentColor"
                stroke-width="2" width="20" height="20">
                <path d="M12 2v4M12 18v4M4.93 4.93l2.83 2.83M16.24 16.24l2.83 2.83M2 12h4M18 12h4
                M4.93 19.07l2.83-2.83M16.24 7.76l2.83-2.83"/>
            </svg> Memproses…`;
            btn.disabled = true;

            // Simulate login -> redirect to booking page
            setTimeout(() => {
                window.location.href = 'booking.html';
            }, 1200);
        }
    });

    // ===========================
    // REGISTER FORM SUBMIT
    // ===========================
    document.getElementById('registerFormEl').addEventListener('submit', (e) => {
        e.preventDefault();
        let valid = true;

        const name = document.getElementById('regName').value.trim();
        const email = document.getElementById('regEmail').value.trim();
        const phone = document.getElementById('regPhone').value.trim();
        const pass = document.getElementById('regPassword').value;
        const agreed = document.getElementById('agreeTerms').checked;

        ['regName', 'regEmail', 'regPhone', 'regPassword'].forEach(id => {
            clearError(id, id + 'Err');
        });
        document.getElementById('regTermsErr').textContent = '';

        if (!name) valid = setError('regName', 'regNameErr', 'Nama wajib diisi');
        if (!email) valid = setError('regEmail', 'regEmailErr', 'Email wajib diisi');
        else if (!emailRx.test(email)) valid = setError('regEmail', 'regEmailErr', 'Format email tidak valid');
        if (!phone) valid = setError('regPhone', 'regPhoneErr', 'Nomor telepon wajib diisi');
        if (!pass) valid = setError('regPassword', 'regPassErr', 'Password wajib diisi');
        else if (pass.length < 8) valid = setError('regPassword', 'regPassErr', 'Password minimal 8 karakter');
        if (!agreed) {
            document.getElementById('regTermsErr').textContent = 'Anda harus menyetujui syarat & ketentuan';
            valid = false;
        }

        if (valid) {
            const btn = document.getElementById('registerSubmit');
            btn.innerHTML = `<svg class="spin" viewBox="0 0 24 24" fill="none" stroke="currentColor"
                stroke-width="2" width="20" height="20">
                <path d="M12 2v4M12 18v4M4.93 4.93l2.83 2.83M16.24 16.24l2.83 2.83M2 12h4M18 12h4
                M4.93 19.07l2.83-2.83M16.24 7.76l2.83-2.83"/>
            </svg> Mendaftar…`;
            btn.disabled = true;

            // Simulate register -> switch to login
            setTimeout(() => {
                btn.innerHTML = '✓ Pendaftaran Berhasil!';
                btn.style.background = 'linear-gradient(135deg, #2ecc71, #27ae60)';
                btn.style.color = '#fff';
                setTimeout(() => showLogin(), 1200);
            }, 1200);
        }
    });

});

/* Spinner CSS injected inline */
const style = document.createElement('style');
style.textContent = `
    @keyframes spin { to { transform: rotate(360deg); } }
    .spin { animation: spin 0.8s linear infinite; }
`;
document.head.appendChild(style);
