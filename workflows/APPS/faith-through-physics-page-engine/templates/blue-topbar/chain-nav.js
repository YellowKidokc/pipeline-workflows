/**
 * CHAIN NAVIGATION — faiththruphysics.com
 * Handles data-chain="N" attribute clicks and opens a slide-out panel
 * showing the same claim across all four lanes: Story, Axiom, Math, Proof.
 * 
 * Usage: Add data-chain="N" to any element. Clicking it opens the panel.
 */

(function(){
  'use strict';

  // ═══════════════════════════════════════════════════════════════════════════
  // CHAIN LINK DATABASE — 18 links, 4 lanes each
  // ═══════════════════════════════════════════════════════════════════════════
  const CHAIN_LINKS = {
    1:{
      story:'2 + 2 = 4. Not because someone decided it. Because reality is ordered, independent of anyone\'s opinion about it. Math exists before minds exist.',
      axiom:'A1 · Mathematical truth is universal and necessary. Denial → no bridges, no computers, no GPS.',
      math:'∀x∀y (S(x) ∧ S(y) → x+y = y+x) · Commutativity is a symmetry. Symmetries generate conservation laws (Noether).',
      proof:'LEAN: commutativity_of_addition · GROUP_AXIOM_001 · zero_sorry'
    },
    2:{
      story:'The bucket has a hole in it. Nothing inside the bucket can fix the bucket. The repair requires something outside the system. This is not theology — it\'s thermodynamics.',
      axiom:'BC2 · Grace External · A closed system cannot increase its own order. Denial → perpetual motion is possible.',
      math:'ℒ = χ(v² − Sₑ) · Zero coherence kills dynamics. The external source term ξRχ is required for survival.',
      proof:'LEAN: closed_system_entropy_increases · THERMO_002 · Noether_conservation'
    },
    3:{
      story:'Von Neumann\'s measurement problem: who watches the watcher? The regress never ends — unless there are three. Not one observer. Not infinite regress. Three.',
      axiom:'Trinity Isomorphism · Three persons, one substance. The Watcher problem resolves at N=3.',
      math:'SU(5) symmetry breaking → SU(3)×SU(2)×U(1) · Three sectors from one unified symmetry.',
      proof:'LEAN: trinity_symplectic_skeleton · THREE_ROOTS · verified_Z3'
    },
    4:{
      story:'Ten physical laws. Ten spiritual laws. Look at the equations — cover the variable names — they\'re the same equation. The same structural difference in the same position, every time.',
      axiom:'Same Equation · Ten laws, ten isomorphisms, one pattern. The asymmetry is always free will.',
      math:'χ = ∭(G·M·E·S·T·K·R·Q·F·C)dΩ · Same product form, two substrates, Φ_agent = ∏aⱼ.',
      proof:'Wolfram Verified · JAX Verified · POF 2828 · March 31, 2026'
    },
    5:{
      story:'How the equation was found — not written, found. A fence builder in Oklahoma at 3 AM, asking questions that sounded insane.',
      axiom:'Discovery, not invention. The equation was already governing reality. We just gave it a name.',
      math:'LLC = χ(t)·(d/dt Σηᵢ)² − S·χ(t) + ξRχ · Sixth Lagrangian in history.',
      proof:'4/4 standard tests passed. 3/3 independent datasets confirmed. 800+ adversarial tests.'
    },
    6:{
      story:'The Lowe Coherence Lagrangian. Ten variables, five symmetry pairs. The equation that describes how reality evolves through time.',
      axiom:'Lagrangian well-posedness: existence, uniqueness, continuous dependence on initial data.',
      math:'χ(t)·(d/dt Σηᵢ)² − S·χ(t) + ξRχ = 0 · Full rank mass matrix, condition number 9.91.',
      proof:'Hadamard well-posedness ✓ · Dirac constraints ✓ · Noether conservation ✓ · Lyapunov stable ✓'
    },
    7:{
      story:'The July 4 inversion. Equilibrium method → forced direction. Start from known physics, derive the spiritual form by symmetry.',
      axiom:'Noether forced direction: every conserved charge in the physical domain has a mirror in the spiritual domain.',
      math:'∂L/∂q̇ᵢ → Qᵢ conserved · Five pairs: G↔Q, M↔F, E↔C, K↔R, S↔T. All anti-correlated at r = −1.0000.',
      proof:'LEAN: noether_charge_conservation · NOETHER_FORCED · five_pairs_verified'
    },
    8:{
      story:'The wavefunction of a quantum system holds all possibilities until observed. Faith is the observation that collapses divine possibility into reality.',
      axiom:'Faith as measurement: the observer is not passive. The choice of where to point attention determines what collapses.',
      math:'iℏ ∂ψ/∂t = Ĥψ · Born rule: P = |⟨x|Ψ⟩|². Faith threshold: F·Q ≥ Θ_c.',
      proof:'Six computational proofs: anti-probable content, zero exploit space, backwards compression, monotonic P(t), distance-invariant coherence, predictive links.'
    },
    9:{
      story:'Gravity bends spacetime toward center. Grace bends reality outward, toward God. Same curvature equation. Opposite sign.',
      axiom:'G_μν = (8πG/c⁴)T_μν + κ·G(x) · The grace term is added curvature, not a different mechanism.',
      math:'F_g = G_s·ψ₁ψ₂/d²·(1−R) · (1−R) = free will asymmetry. R=0: identical to gravity.',
      proof:'Maxwell-Truth Isomorphism: FDTD numerical verification · 0.1% wave speed agreement · <10⁻⁴ energy drift.'
    },
    10:{
      story:'The Spirit as the plus sign of reality. The generator. The one who makes one plus one equal something greater than two.',
      axiom:'Generator: the Spirit is not a force among forces but the principle by which forces combine productively.',
      math:'Φ_agent = ∏aⱼ, j=1..9 · The agent factor is the product of nine free-will couplings. Grace is not additive — it\'s multiplicative.',
      proof:'LEAN: spirit_generator_multiplicative · GRACE_FACTOR · product_form_verified'
    },
    11:{
      story:'The Fruits of the Spirit are not personality traits. They\'re the natural properties of a life bound in Love. Same way a nucleus has properties from the strong force.',
      axiom:'Derivative families: every law produces natural outputs. The Yukawa Law produces the Fruits. The Schrödinger-Heisenberg Law produces the Armor.',
      math:'V(r) = −αs/r + k·r → Love, Joy, Peace, Patience, Kindness, Goodness, Faithfulness, Gentleness, Self-Control.',
      proof:'7 families mapped · 72 terms · 7/7 tests passed · Colossians 1:17 confirmed.'
    },
    12:{
      story:'Math is moral because math and morality share 24 identical ontological properties. Not similar. Identical. Including the properties of God.',
      axiom:'24 properties · 24 matches · 0 exceptions. Necessary, eternal, immutable, simple, consistent, universal, immaterial, foundational.',
      math:'dC/dt = O·G(1−C) − S·C + Ĝ(t) · The equation has a maximum at χ=C. Nobody reaches it alone.',
      proof:'Hume\'s gap dissolved: "ought" = "is" viewed from temporal perspective. The gap was never real.'
    },
    13:{
      story:'The Cross is the unique solution to the moral conservation equation. Sin must be paid for. Grace pays it. Justice and mercy are not in tension — they\'re the same equation.',
      axiom:'Five impossibilities → five properties → one operator. Z3-verified. The cross satisfies all constraints simultaneously.',
      math:'Grace integral cancels entropy integral · This IS a conservation law. Ĝ(t) = β_G·Φ(x)·f_reg(χ)/(S_local+ε).',
      proof:'LEAN: grace_operator_unique · LAW1_GRACE · five_impossibilities · Z3_verified'
    },
    14:{
      story:'Six proofs that no language model can produce the New Testament. Not because it\'s complex. Because it\'s anti-statistical.',
      axiom:'Anti-probable, zero-exploit-space, backwards-compression, monotonic P(t), distance-invariant coherence, predictive links.',
      math:'P(NT | ancient corpus) ≈ 0 for 5 core claims → I = −log₂(0) → ∞ · Infinite surprisal.',
      proof:'6/6 proofs independent. Spearman ρ = 1.00 for P(t). 642 alleged contradictions → 0 genuine. p < 10⁻¹².'
    },
    15:{
      story:'Ten tests run against the same battery used on Newton, Maxwell, Einstein, Dirac, Yang-Mills. The framework passes.',
      axiom:'Gold Standard: Hadamard, Dirac constraints, Noether, Lyapunov, correspondence, symmetry, energy conditions, Monte Carlo, dimensional analysis, Popper.',
      math:'6 clean passes (physical) · 3 conditional · 1 expected fail (dimensional — cross-domain by design).',
      proof:'Physical Review Letters standard · Same rubric · Same code · χ_spirit ≤ χ_phys always · equality iff Φ_agent = 1.'
    },
    16:{
      story:'The door. You knock. Use reveals — self-inspection can\'t answer. The ladder from rock to Christ. Where do you sit?',
      axiom:'Salvation algorithm: six-step formal chain from grace to glorification. Each step has a physics analog.',
      math:'Grace → Faith → Justification → Sanctification → Perseverance → Glorification · Markov chain with absorbing state.',
      proof:'LEAN: salvation_six_step_chain · SALV_ALG · absorbing_state_verified'
    },
    17:{
      story:'Why does God build anything? Why witnesses? Why free will? The thought experiment that opens the framework.',
      axiom:'AS-000 through AS-007: Eight axiom schemata. Each excludes one worldview. Only trinitarian Christianity survives.',
      math:'8 schemata → 33 theorems → 188 instances → 724 corollaries. Compresses the entire framework.',
      proof:'Zero escape routes: deny any axiom → absurdity, self-refutation, or collapse of logic itself.'
    },
    18:{
      story:'The chain closes. Grace begins the repair. Christ completes it. 2+2=4 proves God — not as deduction, as doorway.',
      axiom:'The loop: God → Existence → Distinction → People → World → Enemy → God. The closure IS the gospel.',
      math:'χ = 𝓒 = Christ · Maximum coherence. Ten variables at full coupling. The equation and solution become one.',
      proof:'LEAN: full_chain_closure · CHAIN_18 · loop_verified · grace_begins_repair · christ_completes_it'
    }
  };

  // ═══════════════════════════════════════════════════════════════════════════
  // PANEL LOGIC
  // ═══════════════════════════════════════════════════════════════════════════
  const panel = document.getElementById('chain-panel');
  const overlay = document.getElementById('chain-overlay');
  const linkNumEl = document.getElementById('cp-link-num');
  const storyEl = document.getElementById('cp-story');
  const axiomEl = document.getElementById('cp-axiom');
  const mathEl = document.getElementById('cp-math');
  const proofEl = document.getElementById('cp-proof');

  function openChainPanel(linkNum){
    const data = CHAIN_LINKS[linkNum];
    if(!data) return;
    if(linkNumEl) linkNumEl.textContent = String(linkNum).padStart(2,'0');
    if(storyEl) storyEl.textContent = data.story;
    if(axiomEl) axiomEl.textContent = data.axiom;
    if(mathEl) mathEl.textContent = data.math;
    if(proofEl) proofEl.textContent = data.proof;
    if(panel) panel.classList.add('open');
    if(overlay) overlay.classList.add('open');
    document.body.style.overflow = 'hidden';
  }

  window.closeChainPanel = function(){
    if(panel) panel.classList.remove('open');
    if(overlay) overlay.classList.remove('open');
    document.body.style.overflow = '';
  };

  // ═══════════════════════════════════════════════════════════════════════════
  // ATTACH LISTENERS
  // ═══════════════════════════════════════════════════════════════════════════
  function attachListeners(){
    document.querySelectorAll('[data-chain]').forEach(function(el){
      el.style.cursor = 'pointer';
      el.addEventListener('click',function(e){
        e.preventDefault();
        const num = parseInt(el.dataset.chain,10);
        if(num >= 1 && num <= 18) openChainPanel(num);
      });
    });
  }

  if(document.readyState === 'loading'){
    document.addEventListener('DOMContentLoaded',attachListeners);
  } else {
    attachListeners();
  }

  // Re-scan periodically for dynamically added content
  setInterval(attachListeners,2000);

})();
