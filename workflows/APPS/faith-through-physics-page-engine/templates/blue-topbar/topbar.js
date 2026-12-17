/**
 * TOP BAR INJECTOR — faiththruphysics.com
 * Injects the full top bar system into any page that includes this script.
 * Handles: panel toggle, tab switching, audio player, reading levels.
 */

(function(){
  'use strict';

  // ═══════════════════════════════════════════════════════════════════════════
  // HTML TEMPLATE
  // ═══════════════════════════════════════════════════════════════════════════
  const TOPBAR_HTML = `
<!-- FTP TOP BAR SYSTEM -->
<header class="ftp-top" id="ftpTopBar">
  <div class="ftp-top-inner">
    <a href="/index.html" class="ftp-brand" title="Faith thru Physics">
      <span class="ftp-brand-chi">&chi;</span>
      <span class="ftp-brand-name">Faith thru Physics</span>
    </a>
    <span class="ftp-vdiv"></span>
    <div class="ftp-domains" id="ftpDomains">
      <button class="ftp-domain-pill" data-domain="theology"><span class="ddot"></span><span>Theology</span></button>
      <button class="ftp-domain-pill" data-domain="physics"><span class="ddot"></span><span>Physics</span></button>
      <button class="ftp-domain-pill" data-domain="mathematics"><span class="ddot"></span><span>Math</span></button>
    </div>
    <button class="ftp-chi-badge" id="ftpChiBadge" title="Coherence Score">
      <i class="fas fa-wave-square"></i>
      <span id="ftpChiValue">&chi; 8.3</span>
    </button>
    <span class="ftp-spacer"></span>
    <div class="ftp-levels" id="ftpReadingLevels" role="tablist" aria-label="Reading level">
      <button class="ftp-level" data-level="highschool" role="tab">High School</button>
      <button class="ftp-level active" data-level="college" role="tab">College</button>
      <button class="ftp-level" data-level="phd" role="tab">PhD</button>
    </div>
    <span class="ftp-spacer"></span>
    <div class="ftp-right-cluster">
      <a href="/reference/spiritual-terms.html" class="ftp-tool-link" title="Glossary"><i class="fas fa-book"></i><span>Glossary</span></a>
      <a href="/deep/the-chain.html" class="ftp-tool-link" title="The Chain"><i class="fas fa-link"></i><span>Chain</span></a>
      <a href="/story/the-bucket.html" class="ftp-tool-link" title="The Bucket"><i class="fas fa-play"></i><span>Story</span></a>
      <span class="ftp-vdiv"></span>
      <button class="ftp-search-btn" title="Search (Ctrl+K)" onclick="alert('Search coming soon')">
        <i class="fas fa-search" style="font-size:.55rem"></i>
        <kbd>Ctrl+K</kbd>
      </button>
    </div>
  </div>
</header>

<div class="ftp-panel-toggle" id="ftpPanelToggle">
  <span style="display:flex;align-items:center;gap:.5rem">
    <i class="fas fa-shield-alt" style="color:var(--gold);font-size:.55rem"></i>
    <span>Verification &amp; Proof</span>
    <span class="p-badge ok" id="ftpPanelBadge">3 proofs verified</span>
  </span>
  <i class="fas fa-chevron-down"></i>
</div>

<div class="ftp-panel" id="ftpPanel">
  <div class="ftp-panel-inner">
    <div class="ftp-panel-tabs">
      <button class="ftp-panel-tab active" data-tab="verify" onclick="ftpTop.switchTab('verify')">
        <i class="fas fa-shield-alt" style="margin-right:.3rem"></i>Verification
      </button>
      <button class="ftp-panel-tab" data-tab="claims" onclick="ftpTop.switchTab('claims')">
        <i class="fas fa-bullseye" style="margin-right:.3rem"></i>Claims
      </button>
      <button class="ftp-panel-tab" data-tab="proofs" onclick="ftpTop.switchTab('proofs')">
        <i class="fas fa-project-diagram" style="margin-right:.3rem"></i>Proofs
      </button>
      <button class="ftp-panel-tab" data-tab="mtl" onclick="ftpTop.switchTab('mtl')">
        <i class="fas fa-square-root-alt" style="margin-right:.3rem"></i>Math Translation
      </button>
    </div>
    <div class="ftp-panel-section active" id="tab-verify">
      <div class="ftp-vgrid">
        <div class="ftp-vcard">
          <div class="ftp-vcard-title"><i class="fas fa-check-circle"></i> Axiom Coverage</div>
          <div class="ftp-vcard-body">
            <div class="ftp-vrow"><span class="ftp-vrow-label">Axioms Tested</span><span class="ftp-vrow-value">188/188</span></div>
            <div class="ftp-vrow"><span class="ftp-vrow-label">Coverage</span><span class="ftp-vrow-value">100%</span></div>
            <div class="ftp-meter"><div class="ftp-meter-fill high" style="width:100%"></div></div>
          </div>
        </div>
        <div class="ftp-vcard">
          <div class="ftp-vcard-title"><i class="fas fa-balance-scale"></i> Ten Laws Mapping</div>
          <div class="ftp-vcard-body">
            <div class="ftp-law-list">
              <span class="ftp-law-tag" data-law="1">L1 Gravity/Grace</span>
              <span class="ftp-law-tag" data-law="2">L2 Mass/Meaning</span>
              <span class="ftp-law-tag" data-law="3">L3 EM/Truth</span>
              <span class="ftp-law-tag" data-law="4">L4 Strong/Love</span>
              <span class="ftp-law-tag" data-law="5">L5 Thermo/Judgment</span>
              <span class="ftp-law-tag" data-law="6">L6 Info/Logos</span>
              <span class="ftp-law-tag" data-law="7">L7 Quantum/Faith</span>
              <span class="ftp-law-tag" data-law="8">L8 Relativity/Relationship</span>
              <span class="ftp-law-tag" data-law="9">L9 Weak/Conservation</span>
              <span class="ftp-law-tag" data-law="10">L10 Coherence/Christ</span>
            </div>
          </div>
        </div>
        <div class="ftp-vcard">
          <div class="ftp-vcard-title"><i class="fas fa-wave-square"></i> Chi Coherence Score</div>
          <div class="ftp-vcard-body">
            <div class="ftp-vrow"><span class="ftp-vrow-label">Raw Score</span><span class="ftp-vrow-value">8.3</span></div>
            <div class="ftp-vrow"><span class="ftp-vrow-label">Normalized</span><span class="ftp-vrow-value">8.3/10</span></div>
            <div class="ftp-vrow"><span class="ftp-vrow-label">Fruits Score</span><span class="ftp-vrow-value">9/9</span></div>
            <div class="ftp-meter"><div class="ftp-meter-fill high" style="width:83%"></div></div>
          </div>
        </div>
        <div class="ftp-vcard">
          <div class="ftp-vcard-title"><i class="fas fa-exchange-alt"></i> Isomorphism Detection</div>
          <div class="ftp-vcard-body">
            <div class="ftp-vrow"><span class="ftp-vrow-label">Cross-Domain Bridges</span><span class="ftp-vrow-value">10</span></div>
            <div class="ftp-vrow"><span class="ftp-vrow-label">Physics Processes</span><span class="ftp-vrow-value">10</span></div>
            <div class="ftp-vrow"><span class="ftp-vrow-label">Trinity Mappings</span><span class="ftp-vrow-value">3</span></div>
            <div class="ftp-vrow"><span class="ftp-vrow-label">Master Eq Variables</span><span class="ftp-vrow-value">10/10</span></div>
          </div>
        </div>
        <div class="ftp-vcard">
          <div class="ftp-vcard-title"><i class="fas fa-bullseye"></i> Claims &amp; Kill Conditions</div>
          <div class="ftp-vcard-body">
            <div class="ftp-vrow"><span class="ftp-vrow-label">Claims Extracted</span><span class="ftp-vrow-value">124</span></div>
            <div class="ftp-vrow"><span class="ftp-vrow-label">Load-Bearing</span><span class="ftp-vrow-value">47</span></div>
            <div class="ftp-vrow"><span class="ftp-vrow-label">Kill Conditions</span><span class="ftp-vrow-value">47</span></div>
            <div class="ftp-vrow"><span class="ftp-vrow-label">Contradictions</span><span class="ftp-vrow-value">0</span></div>
          </div>
        </div>
        <div class="ftp-vcard">
          <div class="ftp-vcard-title"><i class="fas fa-chart-pie"></i> Domain Distribution</div>
          <div class="ftp-vcard-body">
            <div class="ftp-vrow"><span class="ftp-vrow-label">Theology</span><span class="ftp-vrow-value">35%</span></div>
            <div class="ftp-vrow"><span class="ftp-vrow-label">Physics</span><span class="ftp-vrow-value">32%</span></div>
            <div class="ftp-vrow"><span class="ftp-vrow-label">Mathematics</span><span class="ftp-vrow-value">33%</span></div>
          </div>
        </div>
      </div>
    </div>
    <div class="ftp-panel-section" id="tab-claims">
      <div style="color:var(--text-dim);font-size:.85rem;padding:1rem;">
        <p><strong>Load-bearing claims</strong> are claims whose falsification would collapse the framework. Each has a published kill condition.</p>
        <p style="margin-top:.5rem">Click any claim in the article text (marked with gold dots) to see its kill condition and verification status.</p>
      </div>
    </div>
    <div class="ftp-panel-section" id="tab-proofs">
      <div style="color:var(--text-dim);font-size:.85rem;padding:1rem;">
        <p><strong>Proof layer:</strong> Formal proofs, Lean theorems, computational verification.</p>
        <p style="margin-top:.5rem">6 computational proofs · Wolfram verified · JAX verified · 478 Lean theorems, zero sorry.</p>
      </div>
    </div>
    <div class="ftp-panel-section" id="tab-mtl">
      <div style="color:var(--text-dim);font-size:.85rem;padding:1rem;">
        <p><strong>Math Translation Layer:</strong> Every equation has a plain-English translation. Every spiritual term has a math handle.</p>
        <p style="margin-top:.5rem">Click any equation to see its MTL breakdown. Click any highlighted term to see its glossary entry.</p>
      </div>
    </div>
  </div>
</div>

<div class="ftp-player-band" id="ftpPlayerBand">
  <div class="ftp-audio-dock" id="ftpAudioDock">
    <div class="ftp-dock-pills" id="ftpDockPills">
      <button class="ftp-dock-pill active" data-src="read"><span class="pill-dot"></span>Read Aloud</button>
      <button class="ftp-dock-pill" data-src="debate"><span class="pill-dot"></span>Debate</button>
      <button class="ftp-dock-pill" data-src="deep"><span class="pill-dot"></span>Deep Dive</button>
      <button class="ftp-dock-pill" data-src="critique"><span class="pill-dot"></span>Critique</button>
    </div>
    <div class="ftp-dock-body" id="ftpDockBody">
      <button class="ftp-dock-play" id="ftpDockPlay"><i class="fas fa-play" id="ftpDockPlayIcon"></i></button>
      <div class="ftp-dock-track-wrap">
        <div class="ftp-dock-track" id="ftpDockTrack"><div class="ftp-dock-fill" id="ftpDockFill"></div></div>
        <div class="ftp-dock-times"><span id="ftpDockCurrent">0:00</span><span id="ftpDockDuration">0:00</span></div>
      </div>
      <button class="ftp-dock-vol" id="ftpDockVol"><i class="fas fa-volume-up"></i></button>
      <select class="ftp-dock-speed" id="ftpDockSpeed" aria-label="Playback speed">
        <option value="0.75">0.75x</option>
        <option value="1" selected>1x</option>
        <option value="1.25">1.25x</option>
        <option value="1.5">1.5x</option>
        <option value="2">2x</option>
      </select>
    </div>
    <div class="ftp-dock-empty" id="ftpDockEmpty" style="display:none">
      <i class="fas fa-clock" style="margin-right:.5rem"></i> Audio coming soon
    </div>
  </div>
</div>
`;

  // ═══════════════════════════════════════════════════════════════════════════
  // INJECT
  // ═══════════════════════════════════════════════════════════════════════════
  function inject(){
    // Don't inject if already present
    if(document.getElementById('ftpTopBar')) return;

    const body = document.body;
    if(!body) return;

    // Create container
    const container = document.createElement('div');
    container.id = 'ftp-topbar-system';
    container.innerHTML = TOPBAR_HTML;

    // Insert at the very start of body
    body.insertBefore(container, body.firstChild);

    // Add body padding to clear fixed topbar
    body.style.paddingTop = '0';

    // Initialize
    initPanel();
    initReadingLevels();
    initAudioDock();
  }

  // ═══════════════════════════════════════════════════════════════════════════
  // PANEL LOGIC
  // ═══════════════════════════════════════════════════════════════════════════
  function initPanel(){
    const toggle = document.getElementById('ftpPanelToggle');
    const panel = document.getElementById('ftpPanel');
    if(!toggle || !panel) return;

    toggle.addEventListener('click', function(){
      const isOpen = panel.classList.toggle('open');
      toggle.classList.toggle('open', isOpen);
    });
  }

  // ═══════════════════════════════════════════════════════════════════════════
  // TAB SWITCHING
  // ═══════════════════════════════════════════════════════════════════════════
  window.ftpTop = window.ftpTop || {};
  window.ftpTop.switchTab = function(tabName){
    document.querySelectorAll('.ftp-panel-tab').forEach(function(t){
      t.classList.toggle('active', t.dataset.tab === tabName);
    });
    document.querySelectorAll('.ftp-panel-section').forEach(function(s){
      s.classList.toggle('active', s.id === 'tab-' + tabName);
    });
  };

  // ═══════════════════════════════════════════════════════════════════════════
  // READING LEVELS
  // ═══════════════════════════════════════════════════════════════════════════
  function initReadingLevels(){
    document.querySelectorAll('.ftp-level').forEach(function(btn){
      btn.addEventListener('click', function(){
        document.querySelectorAll('.ftp-level').forEach(function(b){ b.classList.remove('active'); });
        btn.classList.add('active');
        document.body.setAttribute('data-reading-level', btn.dataset.level);
      });
    });
  }

  // ═══════════════════════════════════════════════════════════════════════════
  // AUDIO DOCK
  // ═══════════════════════════════════════════════════════════════════════════
  function initAudioDock(){
    const pills = document.querySelectorAll('.ftp-dock-pill');
    pills.forEach(function(pill){
      pill.addEventListener('click', function(){
        pills.forEach(function(p){ p.classList.remove('active'); });
        pill.classList.add('active');
        // Show "coming soon" for now
        const empty = document.getElementById('ftpDockEmpty');
        const body = document.getElementById('ftpDockBody');
        if(empty && body){
          if(pill.dataset.src === 'critique' || pill.dataset.src === 'debate' || pill.dataset.src === 'deep'){
            empty.style.display = 'flex';
            body.style.display = 'none';
          } else {
            empty.style.display = 'none';
            body.style.display = 'flex';
          }
        }
      });
    });
  }

  // ═══════════════════════════════════════════════════════════════════════════
  // INIT
  // ═══════════════════════════════════════════════════════════════════════════
  if(document.readyState === 'loading'){
    document.addEventListener('DOMContentLoaded', inject);
  } else {
    inject();
  }
})();
