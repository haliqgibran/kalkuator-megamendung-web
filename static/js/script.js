const sectionButtons = document.querySelectorAll('[data-section]');
const jumpButtons = document.querySelectorAll('[data-section-jump]');
const sections = document.querySelectorAll('.page-section');
const sidebar = document.getElementById('sidebar');
const sidebarToggle = document.getElementById('sidebarToggle');
const themeToggle = document.getElementById('themeToggle');
const themeToggleMobile = document.getElementById('themeToggleMobile');
const historyList = document.getElementById('historyList');
const clearHistoryButton = document.getElementById('clearHistory');
const arithmeticOperation = document.getElementById('arithmeticOperation');
const arithmeticSecondInput = document.getElementById('arithmeticSecondInput');
const logicOperation = document.getElementById('logicOperation');
const logicSecondInput = document.getElementById('logicSecondInput');

let currentHistory = Array.isArray(window.MEGA_MENDUNG_INITIAL_HISTORY)
  ? window.MEGA_MENDUNG_INITIAL_HISTORY
  : [];

const resultContainers = {
  arithmetic: document.getElementById('arithmeticResult'),
  logic: document.getElementById('logicResult'),
  base: document.getElementById('baseResult'),
  temperature: document.getElementById('temperatureResult'),
  currency: document.getElementById('currencyResult'),
  bonus: document.getElementById('bonusResult'),
};

function setActiveSection(sectionName) {
  sections.forEach((section) => {
    section.classList.toggle('active', section.id === `section-${sectionName}`);
  });

  sectionButtons.forEach((button) => {
    button.classList.toggle('active', button.dataset.section === sectionName);
  });

  if (window.innerWidth <= 980) {
    sidebar.classList.remove('open');
  }
}

sectionButtons.forEach((button) => {
  button.addEventListener('click', () => setActiveSection(button.dataset.section));
});

jumpButtons.forEach((button) => {
  button.addEventListener('click', () => setActiveSection(button.dataset.sectionJump));
});

if (sidebarToggle) {
  sidebarToggle.addEventListener('click', () => sidebar.classList.toggle('open'));
}

function applyTheme(theme) {
  const isDark = theme === 'dark';
  document.body.classList.toggle('theme-dark', isDark);
  const label = isDark ? '☀ Mode Terang' : '☾ Mode Gelap';
  if (themeToggle) themeToggle.textContent = label;
  if (themeToggleMobile) themeToggleMobile.textContent = isDark ? '☀' : '☾';
}

function toggleTheme() {
  const nextTheme = document.body.classList.contains('theme-dark') ? 'light' : 'dark';
  localStorage.setItem('mega-mendung-theme', nextTheme);
  applyTheme(nextTheme);
}

const savedTheme = localStorage.getItem('mega-mendung-theme') || 'dark';
applyTheme(savedTheme);
if (themeToggle) themeToggle.addEventListener('click', toggleTheme);
if (themeToggleMobile) themeToggleMobile.addEventListener('click', toggleTheme);

function updateArithmeticVisibility() {
  const isSqrt = arithmeticOperation.value === 'sqrt';
  arithmeticSecondInput.classList.toggle('hidden', isSqrt);
  const input = arithmeticSecondInput.querySelector('input');
  input.required = !isSqrt;
  if (isSqrt) input.value = '';
}

function updateLogicVisibility() {
  const isNot = logicOperation.value === 'not';
  logicSecondInput.classList.toggle('hidden', isNot);
  const input = logicSecondInput.querySelector('input');
  input.required = !isNot;
  if (isNot) input.value = '';
}

if (arithmeticOperation) {
  arithmeticOperation.addEventListener('change', updateArithmeticVisibility);
  updateArithmeticVisibility();
}

if (logicOperation) {
  logicOperation.addEventListener('change', updateLogicVisibility);
  updateLogicVisibility();
}

function formToPayload(form) {
  const payload = { calculator: form.dataset.calculator };
  const formData = new FormData(form);
  formData.forEach((value, key) => {
    payload[key] = value;
  });
  return payload;
}

function escapeHtml(value) {
  return String(value)
    .replaceAll('&', '&amp;')
    .replaceAll('<', '&lt;')
    .replaceAll('>', '&gt;')
    .replaceAll('"', '&quot;')
    .replaceAll("'", '&#039;');
}

function renderResult(data, calculator) {
  const container = resultContainers[calculator];
  if (!container) return;

  container.classList.add('show');
  container.classList.toggle('error', !data.ok);

  if (!data.ok) {
    container.innerHTML = `
      <div class="result-topline">
        <div>
          <span>Validasi Error</span>
          <h3>Input belum dapat diproses</h3>
        </div>
      </div>
      <div class="formula-box">${escapeHtml(data.error || 'Terjadi kesalahan.')}</div>
    `;
    return;
  }

  const item = data.item;
  const steps = item.steps.map((step) => `<li>${escapeHtml(step)}</li>`).join('');
  container.innerHTML = `
    <div class="result-topline">
      <div>
        <span>${escapeHtml(item.category)}</span>
        <h3>${escapeHtml(item.title)}</h3>
      </div>
      <small>${escapeHtml(item.timestamp)}</small>
    </div>
    <div class="result-value">
      <small>Hasil Akhir</small>
      <strong>${escapeHtml(item.result)}</strong>
    </div>
    <div class="formula-box"><strong>Rumus:</strong> ${escapeHtml(item.formula)}</div>
    <ol class="step-list">${steps}</ol>
  `;
}

function renderHistory(history) {
  currentHistory = Array.isArray(history) ? history : [];
  localStorage.setItem('mega-mendung-history-cache', JSON.stringify(currentHistory));

  if (!historyList) return;
  if (currentHistory.length === 0) {
    historyList.innerHTML = '<div class="empty-state">Belum ada riwayat. Lakukan perhitungan pada salah satu kategori.</div>';
    return;
  }

  historyList.innerHTML = currentHistory.map((item) => `
    <article class="history-item">
      <small>${escapeHtml(item.category)} • ${escapeHtml(item.timestamp)}</small>
      <h3>${escapeHtml(item.title)}</h3>
      <p><strong>Hasil:</strong> ${escapeHtml(item.result)}</p>
      <p><strong>Rumus:</strong> ${escapeHtml(item.formula)}</p>
    </article>
  `).join('');
}

async function submitCalculator(form) {
  const calculator = form.dataset.calculator;
  const submitButton = form.querySelector('button[type="submit"]');
  const originalText = submitButton.textContent;

  submitButton.disabled = true;
  submitButton.textContent = 'Memproses...';

  try {
    const response = await fetch('/calculate', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(formToPayload(form)),
    });
    const data = await response.json();
    renderResult(data, calculator);
    if (Array.isArray(data.history)) {
      renderHistory(data.history);
    }
  } catch (error) {
    renderResult({ ok: false, error: 'Koneksi ke server Flask gagal. Pastikan aplikasi masih berjalan.' }, calculator);
  } finally {
    submitButton.disabled = false;
    submitButton.textContent = originalText;
  }
}

document.querySelectorAll('.calculator-form').forEach((form) => {
  form.addEventListener('submit', (event) => {
    event.preventDefault();
    submitCalculator(form);
  });
});

if (clearHistoryButton) {
  clearHistoryButton.addEventListener('click', async () => {
    try {
      const response = await fetch('/clear-history', { method: 'POST' });
      const data = await response.json();
      renderHistory(data.history || []);
    } catch (error) {
      renderHistory([]);
    }
  });
}

if (currentHistory.length === 0) {
  try {
    const cached = JSON.parse(localStorage.getItem('mega-mendung-history-cache') || '[]');
    if (Array.isArray(cached) && cached.length > 0) {
      currentHistory = cached;
    }
  } catch (error) {
    currentHistory = [];
  }
}

renderHistory(currentHistory);
