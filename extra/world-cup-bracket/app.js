// ─────────────────────────────────────────────
//  Data
// ─────────────────────────────────────────────
const GROUPS = [
  { id: 'A', label: 'Group A', teams: ['Mexico', 'South Africa', 'South Korea', 'Czech Republic'] },
  { id: 'B', label: 'Group B', teams: ['Canada', 'Bosnia & Herzegovina', 'Qatar', 'Switzerland'] },
  { id: 'C', label: 'Group C', teams: ['Brazil', 'Morocco', 'Haiti', 'Scotland'] },
  { id: 'D', label: 'Group D', teams: ['United States', 'Paraguay', 'Australia', 'Turkey'] },
  { id: 'E', label: 'Group E', teams: ['Germany', 'Curaçao', 'Ivory Coast', 'Ecuador'] },
  { id: 'F', label: 'Group F', teams: ['Netherlands', 'Japan', 'Tunisia', 'Sweden'] },
  { id: 'G', label: 'Group G', teams: ['Belgium', 'Egypt', 'Iran', 'New Zealand'] },
  { id: 'H', label: 'Group H', teams: ['Spain', 'Cape Verde', 'Saudi Arabia', 'Uruguay'] },
  { id: 'I', label: 'Group I', teams: ['France', 'Senegal', 'Iraq', 'Norway'] },
  { id: 'J', label: 'Group J', teams: ['Argentina', 'Algeria', 'Austria', 'Jordan'] },
  { id: 'K', label: 'Group K', teams: ['Portugal', 'DR Congo', 'Uzbekistan', 'Colombia'] },
  { id: 'L', label: 'Group L', teams: ['England', 'Croatia', 'Ghana', 'Panama'] },
];

// picks[groupId] = { 1: 'team'|null, 2: 'team'|null, 3: 'team'|null, 4: 'team'|null }
const picks = {};
GROUPS.forEach(g => { picks[g.id] = { 1: null, 2: null, 3: null, 4: null }; });
let userName = '';

// ─────────────────────────────────────────────
//  Rank helpers
// ─────────────────────────────────────────────
function getRankForTeam(groupId, team) {
  const g = picks[groupId];
  for (let r = 1; r <= 4; r++) {
    if (g[r] === team) return r;
  }
  return null;
}

function getAssignedTeams(groupId) {
  return Object.values(picks[groupId]).filter(Boolean);
}

function getUnassignedTeam(groupId) {
  const group = GROUPS.find(g => g.id === groupId);
  const assigned = new Set(getAssignedTeams(groupId));
  return group.teams.find(t => !assigned.has(t)) || null;
}

// ─────────────────────────────────────────────
//  Build the groups grid
// ─────────────────────────────────────────────
function buildGrid() {
  const grid = document.getElementById('groups-grid');
  grid.innerHTML = '';

  GROUPS.forEach(g => {
    const card = document.createElement('div');
    card.className = 'group-card';
    card.id = `card-${g.id}`;

    card.innerHTML = `
      <div class="group-header">
        <span class="group-label">${g.label}</span>
        <div style="display:flex;align-items:center;gap:8px;">
          <span class="group-status" id="status-${g.id}">0/4</span>
          <button class="reset-group-btn" data-reset="${g.id}" title="Reset group">Reset</button>
        </div>
      </div>
      <div class="team-list">
        ${g.teams.map(t => `
          <button class="team-btn" data-team="${t}" data-group="${g.id}">
            <span class="rank-badge hidden" id="rb-${g.id}-${t.replace(/[^a-zA-Z0-9]/g,'_')}"></span>
            <span class="btn-text">${t}</span>
          </button>
        `).join('')}
      </div>
    `;

    grid.appendChild(card);
  });
}

// ─────────────────────────────────────────────
//  Assign / unassign team
// ─────────────────────────────────────────────
function assignTeam(groupId, team) {
  const rank = getRankForTeam(groupId, team);
  if (rank) return; // already assigned

  // find lowest available rank
  for (let r = 1; r <= 4; r++) {
    if (!picks[groupId][r]) {
      picks[groupId][r] = team;
      break;
    }
  }

  // auto-assign 4th only when 3 are picked (1 left)
  const assigned = getAssignedTeams(groupId);
  if (assigned.length === 3 && !picks[groupId][4]) {
    const last = getUnassignedTeam(groupId);
    if (last) picks[groupId][4] = last;
  }
}

function unassignTeam(groupId, rank) {
  // remove this rank
  picks[groupId][rank] = null;

  // also clear rank 4 if it was auto-assigned and there are gaps
  // shift down: compact ranks 1-4 so there are no gaps
  const assigned = Object.entries(picks[groupId])
    .filter(([, v]) => v !== null)
    .sort(([a], [b]) => Number(a) - Number(b));

  // clear all
  for (let r = 1; r <= 4; r++) picks[groupId][r] = null;
  // reassign in order
  assigned.forEach(([, v], i) => {
    picks[groupId][i + 1] = v;
  });
}

function resetGroup(groupId) {
  picks[groupId] = { 1: null, 2: null, 3: null, 4: null };
}

// ─────────────────────────────────────────────
//  Update progress & card state
// ─────────────────────────────────────────────
function updateProgress() {
  let fullComplete = 0;

  GROUPS.forEach(g => {
    const count = getAssignedTeams(g.id).length;
    const isDone = count === 4;

    if (isDone) fullComplete++;

    const card = document.getElementById(`card-${g.id}`);
    const status = document.getElementById(`status-${g.id}`);
    card.classList.toggle('complete', isDone);
    status.textContent = isDone ? 'Complete' : `${count}/4`;
  });

  const pct = Math.round((fullComplete / GROUPS.length) * 100);
  document.getElementById('progress-fill').style.width = pct + '%';
  document.getElementById('progress-label').textContent = `${fullComplete} / ${GROUPS.length} groups`;
}

// ─────────────────────────────────────────────
//  Sync button highlights + rank badges
// ─────────────────────────────────────────────
function syncButtons(groupId) {
  const group = GROUPS.find(g => g.id === groupId);

  group.teams.forEach(team => {
    const btn = document.querySelector(`[data-group="${groupId}"][data-team="${team}"]`);
    const rank = getRankForTeam(groupId, team);
    const badge = btn.querySelector('.rank-badge');

    // remove all picked classes
    for (let r = 1; r <= 4; r++) btn.classList.remove(`picked-${r}`);

    if (rank) {
      btn.classList.add(`picked-${rank}`);
      badge.textContent = rank;
      badge.className = `rank-badge rb-${rank}`;
      badge.classList.remove('hidden');
    } else {
      badge.classList.add('hidden');
      badge.textContent = '';
    }
  });
}

// ─────────────────────────────────────────────
//  Team button clicks
// ─────────────────────────────────────────────
document.getElementById('groups-grid').addEventListener('click', e => {
  // Reset group button
  const resetBtn = e.target.closest('.reset-group-btn');
  if (resetBtn) {
    const groupId = resetBtn.dataset.reset;
    resetGroup(groupId);
    syncButtons(groupId);
    updateProgress();
    return;
  }

  const btn = e.target.closest('.team-btn');
  if (!btn) return;

  const { group, team } = btn.dataset;
  const rank = getRankForTeam(group, team);

  if (rank) {
    unassignTeam(group, rank);
  } else {
    assignTeam(group, team);
  }

  syncButtons(group);
  updateProgress();
});

// ─────────────────────────────────────────────
//  Name step
// ─────────────────────────────────────────────
document.getElementById('start-btn').addEventListener('click', () => {
  const val = document.getElementById('name-input').value.trim();
  if (!val) {
    document.getElementById('name-error').textContent = 'Please enter your name';
    return;
  }
  userName = val;
  document.getElementById('name-error').textContent = '';
  document.getElementById('step-name').classList.add('hidden');
  document.getElementById('step-picks').classList.remove('hidden');
});

document.getElementById('name-input').addEventListener('keydown', e => {
  if (e.key === 'Enter') document.getElementById('start-btn').click();
});

// ─────────────────────────────────────────────
//  Reset all
// ─────────────────────────────────────────────
document.getElementById('reset-all-btn').addEventListener('click', () => {
  GROUPS.forEach(g => {
    resetGroup(g.id);
    syncButtons(g.id);
  });
  updateProgress();
  showToast('All picks cleared');
});

// ─────────────────────────────────────────────
//  Validation
// ─────────────────────────────────────────────
function validatePicks() {
  const errors = [];
  GROUPS.forEach(g => {
    const count = getAssignedTeams(g.id);
    if (count.length < 4) {
      errors.push(`${g.label}: please rank all 4 teams`);
    }
  });
  return errors;
}

// ─────────────────────────────────────────────
//  PDF generation
// ─────────────────────────────────────────────
document.getElementById('pdf-btn').addEventListener('click', async () => {
  const errorEl = document.getElementById('picks-error');
  errorEl.textContent = '';

  const errors = validatePicks();
  if (errors.length > 0) {
    errorEl.textContent = errors[0];
    return;
  }

  const btn = document.getElementById('pdf-btn');
  btn.disabled = true;
  btn.innerHTML = '<span class="spinner"></span>Generating PDF...';

  try {
    generatePDF();
    showToast('PDF downloaded!');
  } catch (err) {
    errorEl.textContent = 'Failed to generate PDF. Please try again.';
    console.error(err);
  } finally {
    btn.disabled = false;
    btn.textContent = 'Create PDF';
  }
});

function generatePDF() {
  const { jsPDF } = window.jspdf;
  const doc = new jsPDF({ orientation: 'landscape', unit: 'mm', format: 'a4' });
  const pageW = doc.internal.pageSize.getWidth();
  const margin = 14;
  const contentW = pageW - margin * 2;

  const now = new Date();
  const dateStr = now.toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' });

  doc.setFillColor(15, 17, 23);
  doc.rect(0, 0, pageW, doc.internal.pageSize.getHeight(), 'F');

  // Title
  doc.setTextColor(201, 168, 76);
  doc.setFontSize(20);
  doc.setFont('helvetica', 'bold');
  doc.text('FIFA World Cup 2026', pageW / 2, 16, { align: 'center' });

  doc.setFontSize(11);
  doc.setTextColor(107, 114, 128);
  doc.setFont('helvetica', 'normal');
  doc.text('Group Play Picks', pageW / 2, 23, { align: 'center' });

  doc.setFontSize(10);
  doc.setTextColor(107, 114, 128);
  doc.text(`${userName}`, margin, 30);
  doc.text(dateStr, pageW - margin, 30, { align: 'right' });
  doc.setDrawColor(45, 49, 72);
  doc.line(margin, 33, pageW - margin, 33);

  // Table header
  const colW = contentW / 5; // Group | 1st | 2nd | 3rd | 4th
  const cols = [
    { x: margin, label: 'Group' },
    { x: margin + colW, label: '1st' },
    { x: margin + colW * 2, label: '2nd' },
    { x: margin + colW * 3, label: '3rd' },
    { x: margin + colW * 4, label: '4th' },
  ];
  const headerY = 39;
  const rankColors = [
    null,
    [201, 168, 76],
    [192, 192, 192],
    [205, 127, 50],
    [107, 114, 128],
  ];

  doc.setFontSize(8);
  doc.setFont('helvetica', 'bold');
  doc.setFillColor(26, 29, 39);
  doc.rect(margin, headerY - 4, contentW, 6, 'F');
  cols.forEach(c => {
    doc.setTextColor(107, 114, 128);
    doc.text(c.label, c.x + 2, headerY);
  });

  const rowH = 7;
  let y = headerY + 5;

  GROUPS.forEach((g, i) => {
    if (y > 185) { doc.addPage(); y = 16; }

    const bg = i % 2 === 0 ? [15, 17, 23] : [22, 26, 37];
    doc.setFillColor(...bg);
    doc.rect(margin, y - 4, contentW, rowH, 'F');

    doc.setTextColor(201, 168, 76);
    doc.setFont('helvetica', 'bold');
    doc.setFontSize(8);
    doc.text(g.label, cols[0].x + 2, y);

    for (let r = 1; r <= 4; r++) {
      doc.setTextColor(...rankColors[r]);
      doc.setFont('helvetica', 'normal');
      doc.text(picks[g.id][r] || '—', cols[r].x + 2, y);
    }

    y += rowH;
  });

  doc.save(`WorldCup2026_Picks_${userName.replace(/\s+/g, '_')}.pdf`);
}

// ─────────────────────────────────────────────
//  Build capture HTML
// ─────────────────────────────────────────────
function getCaptureOptions() {
  if (!isMobile()) {
    return {
      columns: 3,
      widthPx: 900,
      padding: '40px 48px',
      titleFontPx: 26,
      subtitleFontPx: 14,
      nameFontPx: 28,
      metaFontPx: 11,
      groupLabelFontPx: 11,
      pickFontPx: 14,
      rankLabelFontPx: 9,
      cardPadding: '10px 12px',
      gapPx: 10,
    };
  }

  return {
    columns: 2,
    widthPx: 640,
    padding: '36px 32px',
    titleFontPx: 30,
    subtitleFontPx: 16,
    nameFontPx: 34,
    metaFontPx: 12,
    groupLabelFontPx: 13,
    pickFontPx: 18,
    rankLabelFontPx: 11,
    cardPadding: '12px 14px',
    gapPx: 12,
  };
}

const RANK_LABELS = ['', '1st', '2nd', '3rd', '4th'];
const RANK_EXPORT_COLORS = ['', '#c9a84c', '#c0c0c0', '#cd7f32', '#6b7280'];

function buildCaptureHTML(opts) {
  const options = opts || getCaptureOptions();
  const now = new Date();
  const dateStr = now.toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' });

  let html = `
    <div style="border:4px solid #ffffff; border-radius:16px; padding:${options.padding}; background:#0f1117;">
      <div style="text-align:center; margin-bottom:28px;">
        <div style="font-size:${options.titleFontPx}px; font-weight:800; color:#c9a84c; letter-spacing:-0.03em;">FIFA World Cup 2026</div>
        <div style="font-size:${options.subtitleFontPx}px; color:#6b7280; margin-top:4px;">Group Play Picks</div>
        <div style="font-size:${options.nameFontPx}px; font-weight:900; color:#c9a84c; margin-top:10px;">${userName}</div>
        <div style="font-size:${options.metaFontPx}px; color:#6b7280; margin-top:4px;">${dateStr}</div>
      </div>
      <div style="display:grid; grid-template-columns:repeat(${options.columns}, 1fr); gap:${options.gapPx}px;">
  `;

  GROUPS.forEach(g => {
    html += `
      <div style="background:#1a1d27; border:1px solid #2d3148; border-radius:10px; padding:${options.cardPadding};">
        <div style="font-size:${options.groupLabelFontPx}px; font-weight:700; color:#c9a84c; letter-spacing:0.04em; margin-bottom:8px;">${g.label}</div>
    `;

    for (let r = 1; r <= 4; r++) {
      const picked = picks[g.id][r] || '—';
      const color = RANK_EXPORT_COLORS[r];
      html += `
        <div style="display:flex; align-items:center; margin-bottom:3px;">
          <span style="font-size:${options.rankLabelFontPx}px; font-weight:700; color:${color}; width:22px; flex-shrink:0;">${RANK_LABELS[r]}</span>
          <span style="font-size:${options.pickFontPx}px; color:#e8eaf0; font-weight:${picked === '—' ? '400' : '600'};">${picked}</span>
        </div>
      `;
    }

    html += '</div>';
  });

  html += '</div></div>';
  return html;
}

// ─────────────────────────────────────────────
//  Open image in new tab
// ─────────────────────────────────────────────
document.getElementById('img-btn').addEventListener('click', async () => {
  const errorEl = document.getElementById('picks-error');
  errorEl.textContent = '';

  const errors = validatePicks();
  if (errors.length > 0) {
    errorEl.textContent = errors[0];
    return;
  }

  const btn = document.getElementById('img-btn');
  btn.disabled = true;
  btn.textContent = 'Loading...';

  try {
    const container = document.getElementById('capture-target');
    const options = getCaptureOptions();
    container.style.width = `${options.widthPx}px`;
    container.style.padding = '0';
    container.innerHTML = buildCaptureHTML(options);

    await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)));
    const canvas = await html2canvas(container, {
      backgroundColor: '#0f1117',
      scale: 2,
      useCORS: true,
      logging: false,
    });

    const dataURL = canvas.toDataURL('image/png');

    const hintHTML = isMobile()
      ? '<div>\uD83D\uDC49 LONG PRESS ABOVE IMAGE</div><div>SAVE TO YOUR GALLERY OR SEND TO CHAT</div>'
      : '<div>\uD83D\uDCBB RIGHT-CLICK IMAGE &rarr; SAVE IMAGE AS OR COPY IMAGE</div><div>THEN ATTACH/PASTE INTO WECHAT</div>';

    document.getElementById('overlay-img').src = dataURL;
    document.getElementById('overlay-hint').innerHTML = hintHTML;
    document.getElementById('img-overlay').classList.remove('hidden');

    showToast(isMobile() ? 'Image ready — long-press to save or send in WeChat' : 'Image ready — right-click to save, then attach in WeChat');
  } catch (err) {
    console.error(err);
    errorEl.textContent = 'Could not generate image';
  } finally {
    btn.disabled = false;
    btn.textContent = 'Create Image';
  }
});

// ─────────────────────────────────────────────
//  Toast
// ─────────────────────────────────────────────
function showToast(msg) {
  const el = document.getElementById('toast');
  el.textContent = msg;
  el.classList.add('show');
  setTimeout(() => el.classList.remove('show'), 2500);
}

// ─────────────────────────────────────────────
//  Image overlay close
// ─────────────────────────────────────────────
document.getElementById('overlay-close').addEventListener('click', () => {
  document.getElementById('img-overlay').classList.add('hidden');
});
document.getElementById('img-overlay').addEventListener('click', e => {
  if (e.target === e.currentTarget) {
    document.getElementById('img-overlay').classList.add('hidden');
  }
});

// ─────────────────────────────────────────────
//  Init
// ─────────────────────────────────────────────
buildGrid();

// ─────────────────────────────────────────────
//  Mobile detection
// ─────────────────────────────────────────────
function isMobile() {
  return /Android|webOS|iPhone|iPad|iPod|BlackBerry|IEMobile|Opera Mini/i.test(navigator.userAgent)
    || (navigator.maxTouchPoints > 0 && window.innerWidth < 768);
}

function applyDeviceLayout() {
  document.body.classList.toggle('is-mobile', isMobile());
}

applyDeviceLayout();
window.addEventListener('resize', applyDeviceLayout);
