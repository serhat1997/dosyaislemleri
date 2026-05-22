/* DocuConvert — Premium JS */

document.addEventListener('DOMContentLoaded', function () {

  /* ── Navbar scroll effect ── */
  const navbar = document.querySelector('.navbar-pro');
  if (navbar) {
    window.addEventListener('scroll', () => {
      navbar.classList.toggle('scrolled', window.scrollY > 20);
    });
  }

  /* ── Loading overlay ── */
  const overlay = document.getElementById('loading-overlay');
  document.querySelectorAll('form').forEach(form => {
    form.addEventListener('submit', function () {
      const btn = form.querySelector('button[type="submit"]');
      if (btn) {
        btn.disabled = true;
        const original = btn.innerHTML;
        btn.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>İşleniyor...';
        btn.dataset.original = original;
      }
      if (overlay) overlay.classList.add('active');
    });
  });

  /* ── Auto-dismiss alerts after 5s ── */
  document.querySelectorAll('.alert-pro[data-auto-dismiss]').forEach(alert => {
    setTimeout(() => {
      alert.style.transition = 'opacity .4s ease, transform .4s ease';
      alert.style.opacity = '0';
      alert.style.transform = 'translateY(-8px)';
      setTimeout(() => alert.remove(), 400);
    }, 5000);
  });

  /* ── Drag & Drop zones ── */
  document.querySelectorAll('.drop-zone').forEach(zone => {
    const input = zone.querySelector('input[type="file"]');
    if (!input) return;

    ['dragenter', 'dragover'].forEach(e =>
      zone.addEventListener(e, ev => { ev.preventDefault(); zone.classList.add('drag-over'); })
    );
    ['dragleave', 'drop'].forEach(e =>
      zone.addEventListener(e, ev => { ev.preventDefault(); zone.classList.remove('drag-over'); })
    );

    zone.addEventListener('drop', ev => {
      const dt = ev.dataTransfer;
      if (dt && dt.files.length) {
        input.files = dt.files;
        input.dispatchEvent(new Event('change'));
      }
    });

    input.addEventListener('change', () => renderFileList(input, zone));
  });

  function renderFileList(input, zone) {
    let list = zone.parentElement.querySelector('.file-list');
    if (!list) {
      list = document.createElement('ul');
      list.className = 'file-list';
      zone.insertAdjacentElement('afterend', list);
    }
    list.innerHTML = '';
    if (!input.files.length) return;
    Array.from(input.files).forEach((f, i) => {
      const li = document.createElement('li');
      li.className = 'file-list-item';
      li.innerHTML = `
        <span class="file-num">${i + 1}</span>
        <i class="bi bi-file-earmark-pdf" style="color:#ef4444;font-size:1.1rem"></i>
        <span class="file-name">${escHtml(f.name)}</span>
        <span class="file-size">${fmtSize(f.size)}</span>
      `;
      list.appendChild(li);
    });
  }

  function escHtml(str) {
    return str.replace(/[&<>"']/g, c =>
      ({ '&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;' }[c])
    );
  }

  function fmtSize(bytes) {
    if (bytes < 1024) return bytes + ' B';
    if (bytes < 1024 * 1024) return (bytes / 1024).toFixed(1) + ' KB';
    return (bytes / 1024 / 1024).toFixed(2) + ' MB';
  }

  /* ── Animated counters (hero stats) ── */
  function animateCounter(el) {
    const target = parseInt(el.dataset.target, 10);
    const duration = 1800;
    const start = performance.now();
    const easeOut = t => 1 - Math.pow(1 - t, 3);
    const tick = now => {
      const p = Math.min((now - start) / duration, 1);
      el.textContent = Math.floor(easeOut(p) * target).toLocaleString('tr-TR');
      if (p < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  }

  const counters = document.querySelectorAll('[data-target]');
  if (counters.length) {
    const io = new IntersectionObserver(entries => {
      entries.forEach(e => {
        if (e.isIntersecting) { animateCounter(e.target); io.unobserve(e.target); }
      });
    }, { threshold: 0.6 });
    counters.forEach(c => io.observe(c));
  }

});
