// script.js — Student Event Hub
// Minimal JS for interactive polish

document.addEventListener('DOMContentLoaded', () => {

  // ── Smooth scroll for nav links (fallback for older browsers) ──
  document.querySelectorAll('a[href^="#"]').forEach(link => {
    link.addEventListener('click', e => {
      const target = document.querySelector(link.getAttribute('href'));
      if (target) {
        e.preventDefault();
        target.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
    });
  });

  // ── Simple contact form feedback ──
  const submitBtn = document.querySelector('.btn-submit');
  if (submitBtn) {
    submitBtn.addEventListener('click', () => {
      const name    = document.getElementById('name')?.value.trim();
      const email   = document.getElementById('email')?.value.trim();
      const message = document.getElementById('message')?.value.trim();

      if (!name || !email || !message) {
        alert('Please fill in all fields before sending.');
        return;
      }

      submitBtn.textContent = 'Message Sent ✓';
      submitBtn.style.background = '#4caf88';
      submitBtn.disabled = true;

      setTimeout(() => {
        submitBtn.textContent = 'Send Message';
        submitBtn.style.background = '';
        submitBtn.disabled = false;
        document.getElementById('name').value    = '';
        document.getElementById('email').value   = '';
        document.getElementById('message').value = '';
      }, 3000);
    });
  }

  // ── Highlight active nav link on scroll ──
  const sections = document.querySelectorAll('section[id]');
  const navLinks  = document.querySelectorAll('.nav-link');

  const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        navLinks.forEach(link => link.classList.remove('active'));
        const active = document.querySelector(`.nav-link[href="#${entry.target.id}"]`);
        if (active) active.classList.add('active');
      }
    });
  }, { threshold: 0.4 });

  sections.forEach(section => observer.observe(section));
});
