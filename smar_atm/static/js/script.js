/**
 * Smart ATM Banking Web System
 * Client-Side JavaScript
 */

document.addEventListener('DOMContentLoaded', function() {
    initPinInputs();
    initBillCards();
    initTheme();
    initAmountCards();
});

/* ================================================
   PIN Input Auto-Advance & Form Handling
   ================================================ */
function initPinInputs() {
    const pinDigits = document.querySelectorAll('.pin-digit');
    const pinForm = document.getElementById('pin-form');
    const pinHidden = document.getElementById('pin-hidden');

    if (pinDigits.length === 0) return;

    pinDigits.forEach((input, index) => {
        // Only allow numbers
        input.addEventListener('input', function(e) {
            this.value = this.value.replace(/[^0-9]/g, '');

            if (this.value.length === 1) {
                this.classList.add('filled');
                // Auto-advance to next input
                if (index < pinDigits.length - 1) {
                    pinDigits[index + 1].focus();
                }
            } else {
                this.classList.remove('filled');
            }

            updateHiddenPin();
        });

        // Handle backspace
        input.addEventListener('keydown', function(e) {
            if (e.key === 'Backspace' && this.value === '' && index > 0) {
                pinDigits[index - 1].focus();
                pinDigits[index - 1].value = '';
                pinDigits[index - 1].classList.remove('filled');
            }

            // Handle Enter on last digit
            if (e.key === 'Enter' && index === pinDigits.length - 1) {
                updateHiddenPin();
                if (pinHidden && pinHidden.value.length === 4) {
                    pinForm.submit();
                }
            }
        });

        // Select all text when focused
        input.addEventListener('focus', function() {
            this.select();
        });

        // Handle paste
        input.addEventListener('paste', function(e) {
            e.preventDefault();
            const pasted = e.clipboardData.getData('text').replace(/[^0-9]/g, '').slice(0, 4);
            for (let i = 0; i < pasted.length && i + index < pinDigits.length; i++) {
                pinDigits[index + i].value = pasted[i];
                pinDigits[index + i].classList.add('filled');
            }
            if (pasted.length + index >= pinDigits.length) {
                pinDigits[pinDigits.length - 1].focus();
            }
            updateHiddenPin();
        });
    });

    function updateHiddenPin() {
        if (!pinHidden) return;
        let pin = '';
        pinDigits.forEach(input => {
            pin += input.value;
        });
        pinHidden.value = pin;
    }

    // Handle form submission
    if (pinForm) {
        pinForm.addEventListener('submit', function(e) {
            updateHiddenPin();
            if (!pinHidden || pinHidden.value.length !== 4) {
                e.preventDefault();
                // Shake animation
                const group = document.querySelector('.pin-input-group');
                if (group) {
                    group.style.animation = 'shake 0.4s ease';
                    setTimeout(() => group.style.animation = '', 400);
                }
            }
        });
    }
}

/* ================================================
   Balance Show/Hide Toggle
   ================================================ */
function toggleBalance() {
    const amount = document.getElementById('balance-value');
    const text = document.getElementById('toggle-text');
    const icon = document.getElementById('eye-icon');

    if (!amount) return;

    if (amount.classList.contains('hidden')) {
        amount.classList.remove('hidden');
        if (text) text.textContent = 'Hide Balance';
        if (icon) {
            icon.innerHTML = '<path d="M17.94 17.94A10.07 10.07 0 0 1 12 20c-7 0-11-8-11-8a18.45 18.45 0 0 1 5.06-5.94M9.9 4.24A9.12 9.12 0 0 1 12 4c7 0 11 8 11 8a18.5 18.5 0 0 1-2.16 3.19m-6.72-1.07a3 3 0 1 1-4.24-4.24"></path><line x1="1" y1="1" x2="23" y2="23"></line>';
        }
    } else {
        amount.classList.add('hidden');
        if (text) text.textContent = 'Show Balance';
        if (icon) {
            icon.innerHTML = '<path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"></path><circle cx="12" cy="12" r="3"></circle>';
        }
    }
}

/* ================================================
   Bill Type Card Selection
   ================================================ */
function initBillCards() {
    const billCards = document.querySelectorAll('.bill-card');
    if (billCards.length === 0) return;

    const allDetailSections = document.querySelectorAll('.bill-detail-section');

    billCards.forEach(card => {
        card.addEventListener('click', function() {
            // Remove selected from all
            billCards.forEach(c => c.classList.remove('selected'));
            // Select this one
            this.classList.add('selected');
            // Check the hidden radio
            const radio = this.querySelector('input[type="radio"]');
            if (radio) radio.checked = true;

            // Show/hide detail sections
            const billType = this.getAttribute('data-bill-type');
            allDetailSections.forEach(section => {
                const isTarget = section.id === 'details-' + billType;
                section.style.display = isTarget ? 'block' : 'none';

                // Disable inputs in hidden sections so they don't submit
                const inputs = section.querySelectorAll('input, select');
                inputs.forEach(inp => {
                    inp.disabled = !isTarget;
                });

                // Add slide-in animation
                if (isTarget) {
                    section.style.animation = 'slideDown 0.3s ease';
                }
            });
        });
    });
}

/* ================================================
   Quick Withdraw Amount Card Selection
   ================================================ */
function initAmountCards() {
    const amountCards = document.querySelectorAll('.amount-card');
    const customInput = document.getElementById('custom-amount');

    if (amountCards.length === 0) return;

    amountCards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            // Visual feedback on hover
        });
    });

    // Clear custom amount when clicking a quick amount
    if (customInput) {
        amountCards.forEach(card => {
            card.addEventListener('click', function() {
                customInput.value = '';
            });
        });

        // Clear quick amount selection style when typing custom
        customInput.addEventListener('input', function() {
            amountCards.forEach(c => c.classList.remove('selected'));
        });
    }
}

/* ================================================
   Theme Toggle (Dark/Light Mode)
   ================================================ */
function initTheme() {
    const saved = localStorage.getItem('atm_theme');
    const toggle = document.getElementById('theme-toggle');

    if (saved === 'dark') {
        document.documentElement.setAttribute('data-theme', 'dark');
        if (toggle) toggle.checked = true;
    }
}

function toggleTheme() {
    const toggle = document.getElementById('theme-toggle');
    if (toggle && toggle.checked) {
        document.documentElement.setAttribute('data-theme', 'dark');
        localStorage.setItem('atm_theme', 'dark');
    } else {
        document.documentElement.removeAttribute('data-theme');
        localStorage.setItem('atm_theme', 'light');
    }
}

/* ================================================
   Shake Animation (for invalid PIN)
   ================================================ */
const shakeStyle = document.createElement('style');
shakeStyle.textContent = `
    @keyframes shake {
        0%, 100% { transform: translateX(0); }
        20% { transform: translateX(-8px); }
        40% { transform: translateX(8px); }
        60% { transform: translateX(-6px); }
        80% { transform: translateX(6px); }
    }
`;
document.head.appendChild(shakeStyle);

/* ================================================
   Confirmation Modals
   ================================================ */
function showModal(id) {
    const modal = document.getElementById(id);
    if (modal) modal.classList.add('active');
}

function hideModal(id) {
    const modal = document.getElementById(id);
    if (modal) modal.classList.remove('active');
}

// Close modal on overlay click
document.addEventListener('click', function(e) {
    if (e.target.classList.contains('modal-overlay')) {
        e.target.classList.remove('active');
    }
});

// Close modal on Escape key
document.addEventListener('keydown', function(e) {
    if (e.key === 'Escape') {
        document.querySelectorAll('.modal-overlay.active').forEach(m => {
            m.classList.remove('active');
        });
    }
});
