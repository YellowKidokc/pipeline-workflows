/**
 * GLOSSARY LINKER — faiththruphysics.com
 * Auto-scans page content for spiritual terms and wraps them in clickable
 * links that show a tooltip with Greek, equation, Law, status, and anti-term.
 * 
 * Usage: Include <script src="/glossary-linker.js" defer></script> on any page.
 * Terms are matched case-insensitively across text nodes.
 */

(function(){
  'use strict';

  // ═══════════════════════════════════════════════════════════════════════════
  // SPIRITUAL TERMS DATABASE
  // ~120 core terms. Expand as needed.
  // ═══════════════════════════════════════════════════════════════════════════
  const GLOSSARY = {
    // Fruits of the Spirit
    'love':{greek:'ἀγάπη (agapē)',law:'Law 4 · Strong Force / Yukawa',status:'LOCKED',anti:'Hatred',eq:'V_L(d) = (−α_L/d + κ·d)·(1−B)',def:'The ground state of the bound system — position of least relational strain. Not emotion; structural alignment.'},
    'joy':{greek:'χαρά (chara)',law:'Law 4 · Resonance',status:'LOCKED',anti:'Orgies / Novelty-seeking',eq:'ω = ω₀',def:'Natural frequency vibration — the tone a life produces when doing exactly what it was designed to do.'},
    'peace':{greek:'εἰρήνη (eirēnē)',law:'Law 4 · Equilibrium',status:'LOCKED',anti:'Discord',eq:'ΣF = 0',def:'All forces properly ordered and balanced. Not absence of conflict but proper alignment of forces.'},
    'patience':{greek:'μακροθυμία (makrothymia)',law:'Law 4 · Heat Capacity',status:'LOCKED',anti:'Impulsivity / Reactivity',eq:'C = Q/ΔT',def:'Heat capacity — absorbs tremendous disruption without changing state. Patient people are enormous, not slow.'},
    'kindness':{greek:'χρηστότης (chrēstotēs)',law:'Law 4 · Catalysis',status:'LOCKED',anti:'Cruelty',eq:'Ea(catalyst) < Ea(uncatalyzed)',def:'Lowers the activation barrier so good things can happen more easily.'},
    'goodness':{greek:'ἀγαθωσύνη (agathōsynē)',law:'Law 4 · Net Positive Work',status:'LOCKED',anti:'Evil / Depletion',eq:'W > 0',def:'Net positive work exported to environment. Leaves places better than found.'},
    'faithfulness':{greek:'πίστις (pistis)',law:'Law 3 · Noether / Time Invariance',status:'LOCKED',anti:'Betrayal',eq:'∂L/∂t = 0 → conserved quantity',def:'Time invariance — what it was yesterday, it is today. The source of everything preserved.'},
    'gentleness':{greek:'πραΰτης (prautēs)',law:'Law 4 · Impedance Matching',status:'LOCKED',anti:'Violence / Force',eq:'Z_in = Z_out',def:'Exactly the right force at exactly the right time. Precision, not weakness.'},
    'self-control':{greek:'ἐγκράτεια (enkrateia)',law:'Law 4 · PID Feedback',status:'LOCKED',anti:'Excess / Addiction',eq:'u(t) = Kp·e(t) + Ki∫e + Kd·de/dt',def:'Self-correcting feedback loop. Not willpower — engineering.'},

    // Core framework terms
    'grace':{greek:'χάρις (charis)',law:'Law 1 · Gravity / Newton-Einstein',status:'LOCKED',anti:'Resistance / Self-sufficiency',eq:'G_μν = (8πG/c⁴)T_μν + κ·G(x)',def:'The opposite curvature — bends reality outward, toward God. Not a force applied but a change in the shape of space.'},
    'gravity':{greek:'βαρύτης',law:'Law 1 · Physical',status:'LOCKED',anti:'—',eq:'F = G·m₁m₂/r²',def:'Curves spacetime toward center. Patient, inescapable, never zero. The weakest force that shaped every galaxy.'},
    'faith':{greek:'πίστις (pistis)',law:'Law 8 · Quantum / Schrödinger-Heisenberg',status:'LOCKED',anti:'Indecision / Passivity',eq:'F·Q ≥ Θ_c',def:'The measurement operator that collapses divine possibility into physical reality. Internal, active, directional.'},
    'truth':{greek:'ἀλήθεια (alētheia)',law:'Law 3 · Electromagnetism / Maxwell',status:'LOCKED',anti:'Falsehood / Noise',eq:'∇²T − (1/λ²)∂²T/∂t² = A·S(x,t)',def:'Self-sustaining signal that propagates without carrier. Not possessed — is what God is.'},
    'sin':{greek:'ἁμαρτία (hamartia)',law:'Law 5 · Entropy / Boltzmann-Clausius',status:'LOCKED',anti:'Righteousness',eq:'ΔS ≥ 0',def:'The universal tendency toward disorder in the moral domain. Curves reality inward toward self.'},
    'entropy':{greek:'ἐντροπία',law:'Law 5 · Thermodynamics',status:'LOCKED',anti:'Negentropy / Order',eq:'dS/dt ≥ 0',def:'Every closed system trends toward chaos. Nothing exempt. The Second Law.'},
    'coherence':{greek:'συνοχή',law:'Master Equation · χ',status:'LOCKED',anti:'Decoherence / Noise',eq:'χ = ∭(G·M·E·S·T·K·R·Q·F·C)dΩ',def:'Total alignment and integration across all ten dimensions. The measure of what holds together.'},
    'christ':{greek:'Χριστός (Christos)',law:'Law 10 · Coherence Identity',status:'LOCKED',anti:'—',eq:'χ = 𝓒 = Christ',def:'Maximum coherence solution. The Logos through whom all things were made IS the coherence the equation measures.'},
    'logos':{greek:'λόγος (logos)',law:'Law 6 · Information / Shannon',status:'LOCKED',anti:'Chaos / Noise',eq:'H = −Σ pᵢ log pᵢ',def:'The fundamental pattern, the divine grammar, the equation beneath all equations. Not "a word" — The Word.'},

    // Armor of God
    'belt of truth':{greek:'ζώνη τῆς ἀληθείας',law:'Law 8 · Phase-Locked Loop',status:'LOCKED',anti:'Deception',eq:'PLL locked',def:'Phase-locked loop keeps everything synchronized. Truth is the reference signal.'},
    'breastplate of righteousness':{greek:'θώραξ τῆς δικαιοσύνης',law:'Law 7 · Conservation Law',status:'LOCKED',anti:'Corruption',eq:'∂ρ/∂t + ∇·J = 0',def:'Protects the core. Maintains the symmetry that prevents the most important things from bleeding out.'},
    'shield of faith':{greek:'θυρεὸς τῆς πίστεως',law:'Law 8 · Faraday Cage',status:'LOCKED',anti:'Doubt / Noise',eq:'E_inside = 0',def:'Blocks external noise completely. Doesn\'t argue with noise — simply doesn\'t let it in.'},
    'helmet of salvation':{greek:'περικεφαλαία τοῦ σωτηρίου',law:'Law 5 · Irreversible Phase Lock',status:'LOCKED',anti:'Condemnation',eq:'ΔG < 0',def:'Thermodynamically spontaneous and permanent phase transition. You can\'t un-boil an egg.'},
    'sword of the spirit':{greek:'μάχαιρα τοῦ πνεύματος',law:'Law 8 · Constructive Interference',status:'LOCKED',anti:'Passivity',eq:'A_total = 2A (in phase)',def:'Only offensive weapon. Coherence of the Word creates constructive interference that cuts through noise.'},

    // Beatitudes
    'poor in spirit':{greek:'πτωχοὶ τῷ πνεύματι',law:'Law 1 · Low Inertia',status:'LOCKED',anti:'Self-sufficiency',eq:'F = ma → high a for low m',def:'Low spiritual mass means high acceleration for a given grace force.'},
    'pure in heart':{greek:'καθαροὶ τῇ καρδίᾳ',law:'Law 3 · Low Noise Floor',status:'LOCKED',anti:'Distortion',eq:'S/N → ∞',def:'When distortion approaches zero, signal-to-noise ratio approaches infinity. Maximum reception.'},
    'peacemakers':{greek:'εἰρηνοποιοί',law:'Law 5 · Equilibrium Restoration',status:'LOCKED',anti:'Strife',eq:'ΣF = 0 globally',def:'Redistribute forces until nothing is being pulled apart.'},

    // Theological concepts
    'trinity':{greek:'τριάς (trias)',law:'Structural · Three-in-One',status:'LOCKED',anti:'—',eq:'Three persons · one substance',def:'Father, Son, Holy Spirit — three distinct persons, one being. Not three gods. Not one person in three modes.'},
    'holy spirit':{greek:'ἅγιον πνεῦμα',law:'Law 2 · Transformer / E=mc²',status:'LOCKED',anti:'—',eq:'C = B·log₂(1 + S/N)',def:'The transformer that converts grace-energy into specific local effects. Nine output modes.'},
    'resurrection':{greek:'ἀνάστασις (anastasis)',law:'Law 8 · Maximum Negentropy',status:'LOCKED',anti:'Death / Decay',eq:'G_Spirit = e^(−Φ) → life from death',def:'Maximum negentropy — order not just restored but perfected. The same law operating in a different domain.'},
    'repentance':{greek:'μετάνοια (metanoia)',law:'Law 9 · Fermi / Beta Decay',status:'LOCKED',anti:'Stagnation',eq:'n → p + e⁻ + ν̄',def:'Not improvement but transmutation. Saul becomes Paul — not a better Saul, a different particle.'},
    'forgiveness':{greek:'ἄφεσις (aphesis)',law:'Law 5 · Entropy Reversal',status:'LOCKED',anti:'Resentment',eq:'ΔS < 0 (open system)',def:'Mini-resurrection. External grace injects negentropy into a system that was running down.'},
    'redemption':{greek:'λύτρωσις (lytrōsis)',law:'Law 9 · Fermi',status:'LOCKED',anti:'Bondage',eq:'Identity change',def:'Doesn\'t improve you — transmutes you. The only force that changes particle identity.'},
    'salvation':{greek:'σωτηρία (sōtēria)',law:'Law 10 · Phase Lock',status:'LOCKED',anti:'Damnation',eq:'Φ_agent → 1, χ = 𝓒',def:'Irreversible phase transition. Not a feeling — thermodynamic spontaneity at ΔG < 0.'},
    'covenant':{greek:'διαθήκη (diathēkē)',law:'Law 4 · Yukawa Bond',status:'LOCKED',anti:'Broken promise',eq:'V(r) = −αs/r + k·r',def:'Freedom inside the bond, increasing pull when you try to leave. The math of love and confinement.'},
    'witness':{greek:'μάρτυς (martys)',law:'Law 3 · Coherence Field',status:'LOCKED',anti:'Silence',eq:'W = witness field',def:'A coherence field generated by lived alignment. Not verbal testimony — radiated truth.'},
    'glorification':{greek:'δοξασμός (doxasmos)',law:'Law 10 · χ = 𝓒',status:'LOCKED',anti:'—',eq:'Maximum coherence',def:'Final state where all asymmetry terms have resolved. What remains is identity.'},

    // Seven churches
    'ephesus':{greek:'Ἔφεσος',law:'Law 9 · Metastable',status:'OPEN',anti:'—',eq:'Long half-life',def:'Doctrinally sound but slowly losing binding energy. Left first love.'},
    'smyrna':{greek:'Σμύρνα',law:'Law 9 · Stable under bombardment',status:'LOCKED',anti:'—',eq:'Proton stability',def:'Faithful under persecution. No correction needed — encouragement only.'},
    'pergamum':{greek:'Πέργαμον',law:'Law 9 · Mixed state',status:'OPEN',anti:'—',eq:'Mixed isotope',def:'Faithful core tolerating corruption. Stop tolerating unstable elements.'},
    'thyatira':{greek:'Θυάτειρα',law:'Law 9 · Unstable core',status:'OPEN',anti:'—',eq:'Alpha decay susceptible',def:'Growing externally but core corrupted. Address the internal source.'},
    'sardis':{greek:'Σάρδεις',law:'Law 9 · Near-complete decay',status:'OPEN',anti:'—',eq:'Short half-life',def:'Has a name for being alive, is dead. Wake up, strengthen what remains.'},
    'philadelphia':{greek:'Φιλαδέλφεια',law:'Law 9 · Fusion-ready',status:'LOCKED',anti:'—',eq:'Hydrogen for fusion',def:'Little power, completely faithful. Hold on — the open door is set.'},
    'laodicea':{greek:'Λαοδίκεια',law:'Law 5 · Thermodynamic equilibrium',status:'OPEN',anti:'—',eq:'ΔT = 0 → no work possible',def:'Lukewarm = no temperature gradient = no work can be done. Entropy in a comfortable chair.'},

    // Physics terms (with spiritual mappings)
    'strong force':{greek:'ισχυρή δύναμη',law:'Law 4 · Physical',status:'LOCKED',anti:'—',eq:'V(r) = −αs/r + k·r',def:'137× stronger than EM. Binds protons into nucleus. Freedom inside bond, confinement when separating.'},
    'electromagnetism':{greek:'ηλεκτρομαγνητισμός',law:'Law 3 · Physical',status:'LOCKED',anti:'—',eq:'∇²E = (1/c²)∂²E/∂t²',def:'Light — self-sustaining information carrier at maximum speed. Cannot be blocked by nothing.'},
    'quantum mechanics':{greek:'κβαντομηχανική',law:'Law 8 · Physical',status:'LOCKED',anti:'—',eq:'iℏ ∂ψ/∂t = Ĥψ',def:'Reality at smallest scale. Superposition, entanglement, observer effect.'},
    'thermodynamics':{greek:'θερμοδυναμική',law:'Law 5 · Physical',status:'LOCKED',anti:'—',eq:'ΔS ≥ 0',def:'The study of energy, heat, and entropy. The Second Law: disorder always increases in closed systems.'},
    'weak force':{greek:'ασθενής δύναμη',law:'Law 9 · Physical',status:'LOCKED',anti:'—',eq:'Γ = G_F²·m⁵/192π³',def:'Only force that changes particle identity. Beta decay. Neutron → proton + electron + antineutrino.'},
    'relativity':{greek:'σχετικότητα',law:'Law 7 · Physical',status:'LOCKED',anti:'—',eq:'ds² = −c²dt² + dx² + dy² + dz²',def:'Space and time are one fabric. Your reference frame determines your experience of reality.'},
    'noether':{greek:'—',law:'Law 7 · Conservation',status:'LOCKED',anti:'—',eq:'∂ρ/∂t + ∇·J = 0',def:'Every symmetry corresponds to a conserved quantity. The universe keeps perfect books.'},
    'decoherence':{greek:'—',law:'Law 8 · Zurek-Zeh',status:'LOCKED',anti:'—',eq:'Γ_decoherence = Γ₀·W',def:'The rate at which quantum systems lose their coherent state. What the enemy weaponizes.'},

    // Gifts of the Spirit
    'wisdom':{greek:'σοφία (sophia)',law:'Law 1+2 · Geodesic optimization',status:'LOCKED',anti:'Folly',eq:'Geodesic path',def:'Finding the shortest path through curved space. Grace bends; wisdom navigates.'},
    'knowledge':{greek:'γνῶσις (gnōsis)',law:'Law 3 · High-bandwidth reception',status:'LOCKED',anti:'Ignorance',eq:'C = B·log₂(1+S/N)',def:'Channel wide open, noise floor low. Not scholarship — pure reception.'},
    'healing':{greek:'ἴαμα (iama)',law:'Law 5 · Local entropy reversal',status:'LOCKED',anti:'Sickness / Decay',eq:'J_ext > σ',def:'External grace injects negentropy into a system running down.'},
    'prophecy':{greek:'προφητεία (prophēteia)',law:'Law 3 · Temporal signal',status:'LOCKED',anti:'—',eq:'Shannon across time dimension',def:'Channel open in the time dimension. Not guessing — reception of future-to-present.'},
    'discernment':{greek:'διάκρισις (diakrisis)',law:'Law 3 · Matched filter',status:'LOCKED',anti:'Deception',eq:'Matched filter detection',def:'Optimal detector for known signal in noise. Detects true vs false when both look identical.'},
    'tongues':{greek:'γλῶσσαι (glōssai)',law:'Law 3 · Cross-channel encoding',status:'LOCKED',anti:'—',eq:'Different carrier frequency',def:'Same information, different encoding. Communication across channels.'},

    // I AM statements
    'bread of life':{greek:'ἄρτος τῆς ζωῆς',law:'Law 3 · Standing wave',status:'LOCKED',anti:'—',eq:'Stationary wave solution',def:'Sustains continuously in place. Truth that feeds rather than merely illuminates.'},
    'light of the world':{greek:'φῶς τοῦ κόσμου',law:'Law 3 · Free-space propagation',status:'LOCKED',anti:'Darkness',eq:'E(r,t) = E₀e^(i(k·r−ωt))',def:'Unrestricted radiation at c. Reveals everything it touches.'},
    'good shepherd':{greek:'ποιμὴν ὁ καλός',law:'Law 3 · Directional antenna',status:'LOCKED',anti:'—',eq:'Focused beam',def:'Aimed signal, not broadcast. Finds the sheep specifically.'},
    'resurrection and life':{greek:'ἡ ἀνάστασις καὶ ἡ ζωή',law:'Law 3 · Zero-loss transmission',status:'LOCKED',anti:'Death',eq:'No attenuation',def:'Signal never degrades no matter distance. Including across death.'},
    'the way':{greek:'ἡ ὁδός',law:'Law 3 · Carrier wave',status:'LOCKED',anti:'—',eq:'Fundamental frequency',def:'The medium through which all truth travels.'},
    'true vine':{greek:'ἡ ἄμπελος ἡ ἀληθινή',law:'Law 3 · Oscillator / Transmitter',status:'LOCKED',anti:'—',eq:'Source field',def:'Where the signal originates. Not a relay — the origin point.'},

    // Master equation variables
    'meaning':{greek:'νόημα',law:'Law 2 · Mass-Energy',status:'LOCKED',anti:'Nihilism',eq:'𝓒 = M·λ²·I',def:'The weight of what matters. E=mc² for the soul.'},
    'holy spirit as transformer':{greek:'πνεῦμα μετασχηματιστής',law:'Law 2 · E=mc²',status:'LOCKED',anti:'—',eq:'E = mc²',def:'Converts energy between forms. Never created, never destroyed.'},

    // Beatitudes continued
    'meek':{greek:'πραεῖς',law:'Law 4 · Impedance matching',status:'LOCKED',anti:'Aggression',eq:'Z_match',def:'Delivering exactly the right force at the right time. Precision, not weakness.'},
    'merciful':{greek:'ἐλεήμονες',law:'Law 5 · Open system',status:'LOCKED',anti:'Harshness',eq:'J_ext flows through',def:'Grace flows in AND out. Channel, not reservoir.'},
    'mourning':{greek:'πενθοῦντες',law:'Law 5 · Entropy awareness',status:'LOCKED',anti:'Denial',eq:'S observed',def:'Seeing clearly that things run down. First condition for wanting transition.'},
    'hunger for righteousness':{greek:'πεινῶντες τὴν δικαιοσύνην',law:'Law 7 · Noether drive',status:'LOCKED',anti:'Apathy',eq:'Seeking symmetry',def:'The hunger itself orients the system toward alignment.'},

    // Core physics variables
    'negentropy':{greek:'—',law:'Law 8 · Open systems',status:'LOCKED',anti:'Entropy',eq:'−S',def:'Local reversal of entropy. Life itself is negentropy. Every living organism.'},
    'entanglement':{greek:'—',law:'Law 9 · Nonlocality',status:'LOCKED',anti:'Separation',eq:'|Ψ⟩ = (|00⟩+|11⟩)/√2',def:'Two particles, one system across any distance. Measure one, other responds instantly.'},
    'wavefunction':{greek:'—',law:'Law 8 · QM',status:'LOCKED',anti:'—',eq:'ψ(x,t)',def:'Complete description of all possibilities for a quantum system.'},
    'phase transition':{greek:'—',law:'Law 5 · Gibbs',status:'LOCKED',anti:'—',eq:'ΔG = ΔH − TΔS < 0',def:'Conditions tip past threshold; system spontaneously reorganizes.'},
  };

  // Plural and variant mappings
  const VARIANTS = {
    'loves':'love','loved':'love','loving':'love',
    'joys':'joy','joyful':'joy',
    'peaces':'peace','peaceful':'peace',
    'graces':'grace','graced':'grace',
    'truths':'truth','true':'truth',
    'sins':'sin','sinned':'sin','sinning':'sin',
    'faiths':'faith',
    'saves':'salvation','saved':'salvation',
    'forgives':'forgiveness','forgave':'forgiveness','forgiven':'forgiveness',
    'repents':'repentance','repented':'repentance',
    'heals':'healing','healed':'healing',
    'prophesies':'prophecy','prophecies':'prophecy',
    'mercies':'mercy','merciful':'mercy',
    'meekness':'meek',
    'gentlenesses':'gentleness',
    'kindnesses':'kindness',
    'patient':'patience',
  };

  // ═══════════════════════════════════════════════════════════════════════════
  // TOOLTIP SYSTEM
  // ═══════════════════════════════════════════════════════════════════════════
  const tipEl = document.getElementById('glossary-tip');
  let tipTimer = null;

  function showTip(term, data, rect){
    if(!tipEl) return;
    const statusClass = data.status === 'LOCKED' ? 'locked' : 'open';
    tipEl.innerHTML = `
      <div style="display:flex;align-items:center;gap:.5rem;margin-bottom:.4rem">
        <span class="tip-term">${term}</span>
        <span class="tip-status ${statusClass}">${data.status}</span>
      </div>
      <div class="tip-greek">${data.greek}</div>
      <div class="tip-law">${data.law}</div>
      <div style="margin:.4rem 0;font-size:.7rem;font-family:'JetBrains Mono',monospace;color:var(--accent-l);background:rgba(0,0,0,.3);padding:.3rem .5rem;border-radius:3px">${data.eq}</div>
      <div style="margin-top:.3rem">${data.def}</div>
      ${data.anti && data.anti !== '—' ? `<div style="margin-top:.4rem;font-size:.72rem;color:var(--asym)">Anti: ${data.anti}</div>` : ''}
      <div style="margin-top:.5rem;font-size:.65rem;color:var(--text-m);border-top:1px solid var(--border);padding-top:.3rem">Click for full definition &rarr;</div>
    `;
    // Position tooltip
    let top = rect.top - 10;
    let left = rect.left + rect.width/2 - 160;
    if(left < 10) left = 10;
    if(left + 320 > window.innerWidth) left = window.innerWidth - 330;
    if(top < 100) top = rect.bottom + 10;
    tipEl.style.top = top + 'px';
    tipEl.style.left = left + 'px';
    tipEl.classList.add('show');
  }

  function hideTip(){
    if(tipEl) tipEl.classList.remove('show');
  }

  // ═══════════════════════════════════════════════════════════════════════════
  // TERM LINKER
  // ═══════════════════════════════════════════════════════════════════════════
  function linkTerms(){
    const walker = document.createTreeWalker(
      document.body, NodeFilter.SHOW_TEXT,
      function(n){
        // Skip script/style/template tags and already-linked elements
        const parent = n.parentElement;
        if(!parent) return NodeFilter.FILTER_REJECT;
        const tag = parent.tagName.toLowerCase();
        if(tag==='script'||tag==='style'||tag==='template'||tag==='code'||tag==='pre') return NodeFilter.FILTER_REJECT;
        if(parent.closest('.glossary-tip')||parent.closest('#chain-panel')) return NodeFilter.FILTER_REJECT;
        if(parent.classList && (parent.classList.contains('glossary-tip')||parent.classList.contains('chain-panel'))) return NodeFilter.FILTER_REJECT;
        // Skip if already inside a link
        if(parent.closest('a')) return NodeFilter.FILTER_REJECT;
        return NodeFilter.FILTER_ACCEPT;
      }
    );

    const nodesToReplace = [];
    let node;
    while(node = walker.nextNode()){
      const text = node.textContent;
      if(!text || text.length < 3) continue;
      // Check if any glossary term appears in this text
      const matchedTerms = [];
      for(const [term, data] of Object.entries(GLOSSARY)){
        const regex = new RegExp('\\b' + escapeRegex(term) + '\\b', 'gi');
        let match;
        while((match = regex.exec(text)) !== null){
          matchedTerms.push({index:match.index, length:match[0].length, term:term, data:data});
        }
      }
      // Check variants
      for(const [variant, canonical] of Object.entries(VARIANTS)){
        const data = GLOSSARY[canonical];
        if(!data) continue;
        const regex = new RegExp('\\b' + escapeRegex(variant) + '\\b', 'gi');
        let match;
        while((match = regex.exec(text)) !== null){
          matchedTerms.push({index:match.index, length:match[0].length, term:canonical, data:data, display:match[0]});
        }
      }
      if(matchedTerms.length === 0) continue;
      // Sort by index
      matchedTerms.sort((a,b)=>a.index-b.index);
      // Remove overlapping matches (keep first)
      const cleanTerms = [matchedTerms[0]];
      for(let i=1;i<matchedTerms.length;i++){
        const last = cleanTerms[cleanTerms.length-1];
        if(matchedTerms[i].index >= last.index + last.length){
          cleanTerms.push(matchedTerms[i]);
        }
      }
      nodesToReplace.push({node:node,terms:cleanTerms});
    }

    // Replace nodes
    for(const item of nodesToReplace){
      const parent = item.node.parentNode;
      if(!parent) continue;
      const text = item.node.textContent;
      const fragment = document.createDocumentFragment();
      let lastIndex = 0;
      for(const m of item.terms){
        // Text before match
        if(m.index > lastIndex){
          fragment.appendChild(document.createTextNode(text.substring(lastIndex,m.index)));
        }
        // The linked term
        const a = document.createElement('a');
        a.className = 'g-term';
        a.href = '/reference/spiritual-terms.html#' + encodeURIComponent(m.term.toLowerCase().replace(/\s+/g,'-'));
        a.textContent = text.substring(m.index,m.index+m.length);
        a.dataset.term = m.term;
        // Tooltip events
        a.addEventListener('mouseenter',function(e){
          const rect = a.getBoundingClientRect();
          if(tipTimer) clearTimeout(tipTimer);
          tipTimer = setTimeout(()=>showTip(m.term,m.data,rect),200);
        });
        a.addEventListener('mouseleave',function(){
          if(tipTimer) clearTimeout(tipTimer);
          tipTimer = setTimeout(hideTip,300);
        });
        fragment.appendChild(a);
        lastIndex = m.index + m.length;
      }
      // Remaining text
      if(lastIndex < text.length){
        fragment.appendChild(document.createTextNode(text.substring(lastIndex)));
      }
      parent.replaceChild(fragment,item.node);
    }
  }

  function escapeRegex(s){return s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')}

  // ═══════════════════════════════════════════════════════════════════════════
  // INIT
  // ═══════════════════════════════════════════════════════════════════════════
  if(document.readyState === 'loading'){
    document.addEventListener('DOMContentLoaded',linkTerms);
  } else {
    linkTerms();
  }

  // Also keep tooltip alive when hovering over it
  if(tipEl){
    tipEl.addEventListener('mouseenter',function(){if(tipTimer)clearTimeout(tipTimer)});
    tipEl.addEventListener('mouseleave',hideTip);
  }

})();
