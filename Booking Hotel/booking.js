/* ===========================
   KugaiWiln Hotel - JavaScript
   =========================== */

document.addEventListener('DOMContentLoaded', () => {

    // ===========================
    // NAVBAR - Scroll Effect & Active Links
    // ===========================
    const navbar = document.getElementById('navbar');
    const navLinks = document.querySelectorAll('.nav-link');
    const sections = document.querySelectorAll('section');

    window.addEventListener('scroll', () => {
        // Navbar scroll style
        if (window.scrollY > 50) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }

        // Active nav link based on scroll position
        let current = '';
        sections.forEach(section => {
            const sectionTop = section.offsetTop - 100;
            if (window.scrollY >= sectionTop) {
                current = section.getAttribute('id');
            }
        });

        navLinks.forEach(link => {
            link.classList.remove('active');
            if (link.getAttribute('href') === '#' + current) {
                link.classList.add('active');
            }
        });
    });

    // ===========================
    // PROFILE DROPDOWN — Click Toggle
    // ===========================
    const navProfile = document.querySelector('.nav-profile');

    if (navProfile) {
        // Toggle dropdown on profile click
        navProfile.addEventListener('click', (e) => {
            e.stopPropagation();
            navProfile.classList.toggle('open');
        });

        // Close dropdown when clicking anywhere else
        document.addEventListener('click', () => {
            navProfile.classList.remove('open');
        });
    }

    // Smooth scroll for nav links
    navLinks.forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const targetId = link.getAttribute('href');
            const target = document.querySelector(targetId);
            if (target) {
                target.scrollIntoView({ behavior: 'smooth' });
            }
        });
    });

    // ===========================
    // ROOM CAROUSEL - Looping Auto-scroll
    // ===========================
    const carouselTrack = document.getElementById('carouselTrack');
    const prevBtn = document.getElementById('prevBtn');
    const nextBtn = document.getElementById('nextBtn');
    const dots = document.querySelectorAll('.dot');
    const totalCards = document.querySelectorAll('.room-card').length;
    let currentIndex = 0;
    let autoSlideInterval;

    function goToSlide(index) {
        // Looping logic
        if (index >= totalCards) index = 0;
        if (index < 0) index = totalCards - 1;
        currentIndex = index;

        carouselTrack.style.transform = `translateX(-${currentIndex * 100}%)`;

        // Update dots
        dots.forEach((dot, i) => {
            dot.classList.toggle('active', i === currentIndex);
        });
    }

    function nextSlide() {
        goToSlide(currentIndex + 1);
    }

    function prevSlide() {
        goToSlide(currentIndex - 1);
    }

    // Auto-scroll
    function startAutoSlide() {
        autoSlideInterval = setInterval(nextSlide, 3500);
    }

    function resetAutoSlide() {
        clearInterval(autoSlideInterval);
        startAutoSlide();
    }

    prevBtn.addEventListener('click', () => {
        prevSlide();
        resetAutoSlide();
    });

    nextBtn.addEventListener('click', () => {
        nextSlide();
        resetAutoSlide();
    });

    dots.forEach((dot, i) => {
        dot.addEventListener('click', () => {
            goToSlide(i);
            resetAutoSlide();
        });
    });

    startAutoSlide();

    // ===========================
    // FORM - Pocket Mode Toggle
    // ===========================
    const pocketToggle = document.getElementById('pocketToggle');
    const formContainer = document.getElementById('formContainer');
    const ctaButton = document.getElementById('ctaButton');
    let formExpanded = false;

    function toggleForm(forceOpen = false) {
        if (forceOpen) {
            formExpanded = true;
        } else {
            formExpanded = !formExpanded;
        }

        formContainer.classList.toggle('expanded', formExpanded);
        pocketToggle.classList.toggle('expanded', formExpanded);

        const toggleText = pocketToggle.querySelector('span');
        toggleText.textContent = formExpanded ? 'Tutup Form Booking' : 'Buka Form Booking';
    }

    pocketToggle.addEventListener('click', () => toggleForm());

    // CTA button opens form
    ctaButton.addEventListener('click', (e) => {
        e.preventDefault();
        toggleForm(true);
        setTimeout(() => {
            document.getElementById('booking').scrollIntoView({ behavior: 'smooth' });
        }, 100);
    });

    // Room card "Pesan Sekarang" buttons also open form
    document.querySelectorAll('.room-card-btn').forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.preventDefault();
            const category = btn.closest('.room-card').dataset.category;

            // Map category to select value
            const categoryMap = {
                'regular': 'Standar',
                'premium': 'Premium',
                'vip': 'VIP'
            };

            toggleForm(true);

            setTimeout(() => {
                document.getElementById('booking').scrollIntoView({ behavior: 'smooth' });
                // Pre-select room category
                const kategoriSelect = document.getElementById('kategori');
                if (categoryMap[category]) {
                    kategoriSelect.value = categoryMap[category];
                }
                // Go to step 2 if step 1 is filled
            }, 200);
        });
    });

    // ===========================
    // MULTI-STEP FORM NAVIGATION
    // ===========================
    const steps = document.querySelectorAll('.step');
    const stepLines = document.querySelectorAll('.step-line');
    const formSteps = document.querySelectorAll('.form-step');
    let currentStep = 1;

    function showStep(stepNum) {
        currentStep = stepNum;

        // Toggle form panels
        formSteps.forEach((panel, i) => {
            panel.classList.toggle('active', i === stepNum - 1);
        });

        // Update step indicators
        steps.forEach((step, i) => {
            step.classList.remove('active', 'completed');
            if (i + 1 === stepNum) {
                step.classList.add('active');
            } else if (i + 1 < stepNum) {
                step.classList.add('completed');
            }
        });

        // Update step lines
        stepLines.forEach((line, i) => {
            line.classList.toggle('active', i < stepNum - 1);
        });

        // If step 3, generate summary
        if (stepNum === 3) {
            generateSummary();
        }
    }

    // Validation
    function validateStep1() {
        let valid = true;

        const nama = document.getElementById('nama');
        const email = document.getElementById('email');
        const telepon = document.getElementById('telepon');

        // Clear previous errors
        clearError(nama, 'namaError');
        clearError(email, 'emailError');
        clearError(telepon, 'teleponError');

        if (!nama.value.trim()) {
            showError(nama, 'namaError', 'Nama lengkap wajib diisi');
            valid = false;
        }

        if (!email.value.trim()) {
            showError(email, 'emailError', 'Email wajib diisi');
            valid = false;
        } else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.value)) {
            showError(email, 'emailError', 'Format email tidak valid');
            valid = false;
        }

        if (!telepon.value.trim()) {
            showError(telepon, 'teleponError', 'Nomor telepon wajib diisi');
            valid = false;
        }

        return valid;
    }

    function validateStep2() {
        let valid = true;

        const kategori = document.getElementById('kategori');
        const checkin = document.getElementById('checkin');
        const checkout = document.getElementById('checkout');

        clearError(kategori, 'kategoriError');
        clearError(checkin, 'checkinError');
        clearError(checkout, 'checkoutError');

        if (!kategori.value) {
            showError(kategori, 'kategoriError', 'Pilih kategori kamar');
            valid = false;
        }

        if (!checkin.value) {
            showError(checkin, 'checkinError', 'Tanggal check-in wajib diisi');
            valid = false;
        }

        if (!checkout.value) {
            showError(checkout, 'checkoutError', 'Tanggal check-out wajib diisi');
            valid = false;
        }

        if (checkin.value && checkout.value && new Date(checkout.value) <= new Date(checkin.value)) {
            showError(checkout, 'checkoutError', 'Check-out harus setelah check-in');
            valid = false;
        }

        return valid;
    }

    function showError(input, errorId, message) {
        input.classList.add('error');
        document.getElementById(errorId).textContent = message;
    }

    function clearError(input, errorId) {
        input.classList.remove('error');
        document.getElementById(errorId).textContent = '';
    }

    // Clear error on focus
    document.querySelectorAll('.form-group input, .form-group select, .form-group textarea').forEach(el => {
        el.addEventListener('focus', () => {
            el.classList.remove('error');
            const errorEl = el.parentElement.querySelector('.error-msg');
            if (errorEl) errorEl.textContent = '';
        });
    });

    // Step navigation buttons
    document.getElementById('toStep2').addEventListener('click', () => {
        if (validateStep1()) showStep(2);
    });

    document.getElementById('backToStep1').addEventListener('click', () => showStep(1));

    document.getElementById('toStep3').addEventListener('click', () => {
        if (validateStep2()) showStep(3);
    });

    document.getElementById('backToStep2').addEventListener('click', () => showStep(2));

    // Generate booking summary
    function generateSummary() {
        const nama = document.getElementById('nama').value;
        const email = document.getElementById('email').value;
        const kategori = document.getElementById('kategori').value;
        const checkin = document.getElementById('checkin').value;
        const checkout = document.getElementById('checkout').value;

        let harga = 0;
        if (kategori === 'Standar') harga = 350000;
        if (kategori === 'VIP') harga = 1000000;
        if (kategori === 'Premium') harga = 650000;

        const nights = Math.ceil((new Date(checkout) - new Date(checkin)) / (1000 * 60 * 60 * 24));
        const total = harga * nights;

        const formatDate = (dateStr) => {
            return new Date(dateStr).toLocaleDateString('id-ID', {
                day: 'numeric',
                month: 'long',
                year: 'numeric'
            });
        };

        document.getElementById('bookingSummary').innerHTML = `
            <h4>Ringkasan Booking</h4>
            <div class="summary-row">
                <span class="label">Nama</span>
                <span class="value">${nama}</span>
            </div>
            <div class="summary-row">
                <span class="label">Email</span>
                <span class="value">${email}</span>
            </div>
            <div class="summary-row">
                <span class="label">Kategori</span>
                <span class="value">${kategori}</span>
            </div>
            <div class="summary-row">
                <span class="label">Check-in</span>
                <span class="value">${formatDate(checkin)}</span>
            </div>
            <div class="summary-row">
                <span class="label">Check-out</span>
                <span class="value">${formatDate(checkout)}</span>
            </div>
            <div class="summary-row">
                <span class="label">Jumlah Malam</span>
                <span class="value">${nights} malam</span>
            </div>
            <div class="summary-row">
                <span class="label">Harga / Malam</span>
                <span class="value">Rp ${harga.toLocaleString('id-ID')}</span>
            </div>
            <div class="summary-row total">
                <span class="label">Total Pembayaran</span>
                <span class="value">Rp ${total.toLocaleString('id-ID')}</span>
            </div>
        `;
    }

    // Submit booking
    document.getElementById('submitBooking').addEventListener('click', () => {
        const setuju = document.getElementById('setuju');
        const setujuError = document.getElementById('setujuError');

        if (!setuju.checked) {
            setujuError.textContent = 'Anda harus menyetujui syarat & ketentuan';
            return;
        }
        setujuError.textContent = '';

        // Hide form, show success
        document.getElementById('bookingForm').style.display = 'none';
        document.querySelector('.step-indicator').style.display = 'none';
        document.getElementById('successMessage').classList.add('show');
    });

    // Reset form
    document.getElementById('resetForm').addEventListener('click', () => {
        document.getElementById('bookingForm').reset();
        document.getElementById('bookingForm').style.display = 'block';
        document.querySelector('.step-indicator').style.display = 'flex';
        document.getElementById('successMessage').classList.remove('show');
        showStep(1);
    });

    // ===========================
    // SET MIN DATE FOR CHECKIN
    // ===========================
    const today = new Date().toISOString().split('T')[0];
    document.getElementById('checkin').setAttribute('min', today);

    document.getElementById('checkin').addEventListener('change', (e) => {
        document.getElementById('checkout').setAttribute('min', e.target.value);
    });

});
