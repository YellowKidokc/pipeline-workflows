<!-- source: Claude - Asking for something illogical.md · part 30 -->
2. **Turn the card over:** the **back** shows what holds it up: its evidence, its proof, and the receipt (Lean, Z3, or "admitted," with the premise named).
3. **Open the atom:** the full **Story View** page: path, bridges, mirror, kill conditions.

Same card, same three depths, on every sentence of every paper. The paper stays readable, and nothing about the rigor is hidden.

**And the graph builds itself:** every published paper contributes its atoms as dots. The series map is just the dots from one series, and the big graph is all of them, filtered through whichever lens a reader picks (arguments, axioms, Laws, doctrines, worldviews, and so on). Clicking moves down the stack: graph → map → paper → the exact sentence.

Let me put this in the design folder next to the living-site design, so it's on file with the four files named:

Saved as **`07_THE_NAVIGATION_STACK.md`**, next to the living-site design: the four levels, which of your four prototypes is which, the card-that-turns-over rule, how the graph builds itself from each paper's atoms, and the next four build steps.

The missing piece is the one we already talked about: **the paper page itself** (Paper tab, Ledger tab, cards in the margin), which sits between the map and the sentence. The Atom Ledger becomes its Ledger tab, and the Story View is where a card goes when you open it all the way. When you're ready, I'd build that page using Grace Necessity as the first real paper, so all four levels can finally link into one path.

---

## 🙋 User

Yeah but I mean no I know but I haven't seen it all the way down like I haven't seen the whole thing put together in the right way does that make sense I don't know I just need to see it you know

---

## 🤖 Claude

You need to see it whole, and you're right that a description isn't the same thing. I'll build one working page with every level wired together, using real content from this week (the Grace series: the Wall, GRACE-001, free choice, the justification bridge, the gravity bridge that failed) so you can click from the big graph all the way down to a single sentence and its proof. First, the design guidance this environment requires:

### navigation_stack_prototype.html

~~~html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Faith thru Physics — the whole stack, graph to sentence</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Crimson+Text:ital,wght@0,400;0,600;1,400&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root{
  --bg:#f3f2ee; --surface:#fbfaf7; --surface2:#ebe9e2; --line:#d6d3c9; --text:#1d1c19; --dim:#5d5a52; --muted:#8a867b;
  --gold:#9a7417; --gold-soft:rgba(154,116,23,.12);
  --w-proved:#9a7417; --w-cond:#1f8a74; --w-adm:#3a6fb5; --w-unv:#7d7a72; --w-fail:#b23a3a;
  --serif:'Crimson Text',Georgia,'Times New Roman',serif;
  --sans:'Inter',system-ui,-apple-system,'Segoe UI',sans-serif;
  color-scheme:light;
  box-sizing:border-box;
  padding-top:env(safe-area-inset-top,0px); padding-bottom:env(safe-area-inset-bottom,0px);
}
@media (prefers-color-scheme:dark){
  :root:not([data-theme="light"]){
    --bg:#050505; --surface:#0d0d0c; --surface2:#171715; --line:#2a2925; --text:#e5e3df; --dim:#a19e96; --muted:#6d6a63;
    --gold:#d4af37; --gold-soft:rgba(212,175,55,.10);
    --w-proved:#d4af37; --w-cond:#3bb39a; --w-adm:#7cb2ff; --w-unv:#8f8c85; --w-fail:#e06464;
    color-scheme:dark;
  }
}
:root[data-theme="dark"]{
  --bg:#050505; --surface:#0d0d0c; --surface2:#171715; --line:#2a2925; --text:#e5e3df; --dim:#a19e96; --muted:#6d6a63;
  --gold:#d4af37; --gold-soft:rgba(212,175,55,.10);
  --w-proved:#d4af37; --w-cond:#3bb39a; --w-adm:#7cb2ff; --w-unv:#8f8c85; --w-fail:#e06464;
  color-scheme:dark;
}
*,*::before,*::after{box-sizing:border-box}
html{scroll-padding-top:calc(env(safe-area-inset-top,0px) + 64px)}
body{margin:0;background:var(--bg);color:var(--text);font-family:var(--sans);font-size:15px;line-height:1.5}
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);z-index:10;background:var(--surface)}
a{color:inherit}
button{font:inherit;color:inherit;cursor:pointer}
:focus-visible{outline:2px solid var(--gold);outline-offset:2px}

/* top bar: breadcrumb is the navigation */
.bar{position:sticky;top:env(safe-area-inset-top,0px);z-index:5;background:var(--surface);border-bottom:1px solid var(--line)}
.bar-in{max-width:1180px;margin:0 auto;padding:12px 20px;display:flex;align-items:center;gap:16px;flex-wrap:wrap}
.brand{font-family:var(--serif);font-size:19px;color:var(--gold);text-decoration:none;white-space:nowrap}
.crumbs{display:flex;flex-wrap:wrap;gap:6px;align-items:center;font-size:13px;color:var(--dim);flex:1;min-width:0}
.crumbs a{text-decoration:none;color:var(--dim);padding:2px 6px;border-radius:4px}
.crumbs a:hover{color:var(--text);background:var(--surface2)}
.crumbs .sep{color:var(--muted)}
.crumbs .here{color:var(--text);font-weight:500}
.theme{background:none;border:1px solid var(--line);border-radius:6px;padding:4px 10px;font-size:12px;color:var(--dim)}

main{max-width:1180px;margin:0 auto;padding:28px 20px 80px}
.view{display:none}.view.on{display:block}
h1,h2,h3{font-family:var(--serif);font-weight:600;line-height:1.2;margin:0}
.lede{font-family:var(--serif);font-size:20px;color:var(--dim);max-width:62ch;margin:10px 0 0}

/* warrant legend & dots: the one bold system */
.w-proved{--w:var(--w-proved)} .w-cond{--w:var(--w-cond)} .w-adm{--w:var(--w-adm)} .w-unv{--w:var(--w-unv)} .w-fail{--w:var(--w-fail)}
.legend{display:flex;flex-wrap:wrap;gap:14px;font-size:12.5px;color:var(--dim);margin:14px 0 0}
.legend span{display:inline-flex;align-items:center;gap:6px}
.legend i{width:10px;height:10px;border-radius:50%;background:var(--w);display:inline-block}

/* graph */
.lenses{display:flex;flex-wrap:wrap;gap:8px;margin:20px 0 12px}
.lens{background:var(--surface);border:1px solid var(--line);border-radius:999px;padding:6px 14px;font-size:13px;color:var(--dim)}
.lens[aria-pressed="true"]{border-color:var(--gold);color:var(--text);background:var(--gold-soft)}
.graph-wrap{background:var(--surface);border:1px solid var(--line);border-radius:10px;overflow-x:auto}
svg.graph{display:block;width:100%;min-width:760px;height:auto}
.edge{stroke:var(--line);stroke-width:1.2}
.edge.fail{stroke:var(--w-fail);stroke-dasharray:4 4;opacity:.7}
.gnode{cursor:pointer}
.gnode circle{fill:var(--w);stroke:var(--surface);stroke-width:3;transition:opacity .2s}
.gnode text{font-size:12.5px;fill:var(--text);font-family:var(--sans)}
.gnode.dim circle,.gnode.dim text{opacity:.18}
.gnode:focus-visible circle{stroke:var(--text)}
.ghost circle{fill:var(--surface2);stroke:var(--line)}
.ghost text{fill:var(--muted);font-size:12px}
.hull{fill:var(--gold-soft);stroke:var(--gold);stroke-width:1;stroke-dasharray:3 5;cursor:pointer}
.hull-label{font-family:var(--serif);font-size:17px;fill:var(--gold);cursor:pointer}
.hint{font-size:13px;color:var(--muted);margin:10px 2px 0}

/* map */
.map{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:28px;margin-top:24px}
.spine{position:relative;padding-left:22px;border-left:2px solid var(--line)}
.step{position:relative;margin:0 0 18px}
.step::before{content:"";position:absolute;left:-29px;top:14px;width:12px;height:12px;border-radius:50%;background:var(--w);box-shadow:0 0 0 4px var(--bg)}
.step h3{font-size:13px;font-family:var(--sans);font-weight:500;color:var(--muted);margin:0 0 6px}
.mcard{display:block;width:100%;text-align:left;background:var(--surface);border:1px solid var(--line);border-left:3px solid var(--w);border-radius:8px;padding:12px 14px;margin:0 0 8px}
.mcard:hover{border-color:var(--w)}
.mcard b{font-family:var(--serif);font-size:18px;font-weight:600;display:block}
.mcard span{color:var(--dim);font-size:13.5px}
.papers h2{font-size:22px;margin:0 0 12px}
.pcard{display:block;width:100%;text-align:left;background:var(--surface);border:1px solid var(--line);border-radius:8px;padding:14px;margin:0 0 10px}
.pcard.live{border-color:var(--gold)}
.pcard b{font-family:var(--serif);font-size:18px;display:block}
.pcard span{font-size:13px;color:var(--dim)}
.pcard em{font-style:normal;font-size:12px;color:var(--gold)}
.pcard[disabled]{cursor:default;opacity:.7}

/* paper */
.card10{background:var(--surface);border:1px solid var(--line);border-radius:10px;margin:0 0 22px}
.card10 summary{list-style:none;cursor:pointer;padding:12px 16px;display:flex;gap:10px;align-items:baseline;flex-wrap:wrap}
.card10 summary::-webkit-details-marker{display:none}
.card10 summary b{font-family:var(--serif);font-size:17px}
.card10 summary small{color:var(--muted);font-size:12.5px}
.card10 dl{display:grid;grid-template-columns:140px 1fr;gap:8px 16px;margin:0;padding:4px 16px 16px;font-size:14px}
.card10 dt{color:var(--muted)} .card10 dd{margin:0}
.tabs{display:flex;gap:4px;border-bottom:1px solid var(--line);margin:0 0 26px}
.tab{background:none;border:0;border-bottom:2px solid transparent;padding:10px 14px;font-size:14px;color:var(--dim);margin-bottom:-1px}
.tab[aria-selected="true"]{color:var(--text);border-bottom-color:var(--gold)}
.paperwrap{display:grid;grid-template-columns:minmax(0,680px) 320px;gap:40px}
.prose{font-family:var(--serif);font-size:20px;line-height:1.65}
.prose h1{font-size:40px;margin:0 0 6px}
.prose .by{font-family:var(--sans);font-size:13px;color:var(--muted);margin:0 0 30px}
.sec{position:relative;margin:0 0 34px}
.sec h2{font-size:26px;margin:0 0 4px}
.depth{font-family:var(--sans);font-size:12px;color:var(--muted);margin:0 0 10px;display:flex;gap:6px;align-items:center}
.depth i{display:inline-block;width:22px;height:4px;border-radius:2px;background:var(--line)}
.depth i.on{background:var(--gold)}
.prose p{margin:0 0 16px}
.prose blockquote{margin:0 0 16px;padding:0 0 0 16px;border-left:2px solid var(--gold);color:var(--dim);font-style:italic}
.mk{background:none;border:0;padding:0 1px;vertical-align:super;font-family:var(--sans);font-size:11px;font-weight:600;color:var(--w);line-height:0}
.mk::before{content:"";display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--w);margin-right:2px;vertical-align:1px}
.claimtext{border-bottom:1px solid transparent}
.claimtext.lit{background:var(--gold-soft);border-bottom-color:var(--gold)}
.formal{font-family:var(--sans);font-size:14.5px;line-height:1.6;background:var(--surface);border:1px solid var(--line);border-radius:8px;padding:12px 14px;margin:0 0 16px;color:var(--dim)}
.formal code{font-size:13px;color:var(--text)}

/* margin card that turns over */
.margin{position:relative}
.sticky{position:sticky;top:calc(env(safe-area-inset-top,0px) + 76px)}
.flip{perspective:1200px}
.flip-in{position:relative;transition:transform .5s ease;transform-style:preserve-3d}
.flip.over .flip-in{transform:rotateY(180deg)}
.face,.back{background:var(--surface);border:1px solid var(--line);border-top:3px solid var(--w);border-radius:10px;padding:16px;backface-visibility:hidden;-webkit-backface-visibility:hidden}
.back{position:absolute;inset:0;transform:rotateY(180deg);overflow:auto}
.cid{font-size:12px;color:var(--muted)}
.ctext{font-family:var(--serif);font-size:19px;line-height:1.4;margin:6px 0 12px}
.grade{display:grid;grid-template-columns:auto 1fr;gap:4px 12px;font-size:13px;margin:0 0 14px}
.grade dt{color:var(--muted)} .grade dd{margin:0}
.grade .wv{color:var(--w);font-weight:600}
.cbtns{display:flex;gap:8px;flex-wrap:wrap}
.cbtn{background:var(--surface2);border:1px solid var(--line);border-radius:6px;padding:6px 12px;font-size:13px}
.cbtn.primary{border-color:var(--gold);color:var(--gold)}
.back h4{font-family:var(--sans);font-size:13px;font-weight:600;margin:12px 0 4px;color:var(--dim)}
.back h4:first-of-type{margin-top:0}
.back p{font-size:13.5px;margin:0 0 4px}
.empty{color:var(--muted);font-size:14px;font-family:var(--serif);font-style:italic;padding:18px;border:1px dashed var(--line);border-radius:10px}

/* ledger */
.tablewrap{overflow-x:auto;border:1px solid var(--line);border-radius:10px;background:var(--surface)}
table{border-collapse:collapse;width:100%;font-size:13.5px;min-width:820px}
th,td{text-align:left;padding:10px 12px;border-bottom:1px solid var(--line);vertical-align:top}
th{font-weight:500;color:var(--muted);font-size:12.5px}
tr:last-child td{border-bottom:0}
td .wv{color:var(--w);font-weight:600}
.rowlink{background:none;border:0;padding:0;text-align:left;font-family:var(--serif);font-size:16px;text-decoration:underline;text-decoration-color:var(--line);text-underline-offset:3px}
.ledger h2{font-size:24px;margin:30px 0 10px}
.note{font-size:14px;color:var(--dim);max-width:70ch}

/* atom page */
.atom{max-width:820px}
.atom .id{font-size:13px;color:var(--muted)}
.atom h1{font-size:34px;margin:6px 0 14px;border-left:4px solid var(--w);padding-left:14px}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 26px}
.chip{border:1px solid var(--line);border-radius:999px;padding:4px 12px;font-size:12.5px;color:var(--dim);background:var(--surface)}
.chip b{color:var(--text);font-weight:500}
.chip.w{border-color:var(--w);color:var(--w)}
.asec{border-top:1px solid var(--line);padding:18px 0}
.asec h2{font-size:21px;margin:0 0 10px}
.asec p{margin:0 0 8px;max-width:70ch}
.links{display:flex;flex-wrap:wrap;gap:8px}
.alink{background:var(--surface);border:1px solid var(--line);border-left:3px solid var(--w);border-radius:6px;padding:6px 10px;font-size:13.5px;text-align:left}
.ctx{background:none;border:1px solid var(--gold);color:var(--gold);border-radius:6px;padding:7px 14px;font-size:13.5px}

@media (max-width:900px){
  .map{grid-template-columns:1fr}
  .paperwrap{grid-template-columns:1fr}
  .margin{position:fixed;left:0;right:0;bottom:0;z-index:6;padding:0 12px calc(env(safe-area-inset-bottom,0px) + 12px)}
  .margin .sticky{position:static}
  .margin .empty{display:none}
  .prose{font-size:19px}
}
@media (prefers-reduced-motion:reduce){.flip-in{transition:none}.gnode circle{transition:none}}
</style>
</head>
<body>
<header class="bar"><div class="bar-in">
  <a class="brand" href="#graph">Faith thru Physics</a>
  <nav class="crumbs" id="crumbs" aria-label="Where you are"></nav>
  <button class="theme" id="theme" type="button">Light / dark</button>
</div></header>

<main>
<!-- LEVEL 1: THE GRAPH -->
<section class="view" id="v-graph" aria-labelledby="g-h">
  <h1 id="g-h" style="font-size:36px">Every claim we’ve published, as one graph</h1>
  <p class="lede">Each dot is one claim from one paper. Choose a way of looking at them, then open a series or a single claim.</p>
  <div class="legend" aria-label="Dot colors show the warrant">
    <span class="w-proved"><i></i>Proved</span><span class="w-cond"><i></i>Proved, if a named premise holds</span>
    <span class="w-adm"><i></i>Admitted</span><span class="w-unv"><i></i>Open or undetermined</span><span class="w-fail"><i></i>Tested and failed</span>
  </div>
  <div class="lenses" id="lenses" role="group" aria-label="Ways of looking"></div>
  <div class="graph-wrap"><svg class="graph" id="graph" viewBox="0 0 960 560" role="img" aria-label="Graph of claims"></svg></div>
  <p class="hint">Gray dots belong to series not yet published in this format. The gold outline is the Grace series: select it to open its map.</p>
</section>

<!-- LEVEL 2: THE SERIES MAP -->
<section class="view" id="v-map" aria-labelledby="m-h">
  <h1 id="m-h" style="font-size:36px">The Grace series</h1>
  <p class="lede">How the claims hold each other up, from the ground to the bridge, and which papers carry them.</p>
  <div class="map">
    <div class="spine" id="spine"></div>
    <aside class="papers">
      <h2>Papers in this series</h2>
      <button class="pcard live" type="button" data-go="paper"><em>Published here</em><b>Paper I: Grace Necessity</b><span>The claim, the walk, and what would kill it.</span></button>
      <button class="pcard" type="button" disabled><em>Next</em><b>Paper II: The strongest objections</b><span>Compatibilism, real moral change, open systems, the rival model.</span></button>
      <button class="pcard" type="button" disabled><em>Waits on an independent consequence</em><b>Paper III: Does the structure travel?</b><span>Only if the mapping predicts something it wasn’t built to fit.</span></button>
    </aside>
  </div>
</section>

<!-- LEVEL 3: THE PAPER -->
<section class="view" id="v-paper" aria-label="Paper I: Grace Necessity">
  <details class="card10">
    <summary><b>The 10-second card</b><small>Ground, claim, grade, and the fastest way to break it</small></summary>
    <dl>
      <dt>Ground</dt><dd>God is (A0).</dd>
      <dt>Question</dt><dd>Can a person restore themselves from the inside?</dd>
      <dt>Claim</dt><dd>No. Restoration has to come from outside the person, and it never overrides their answer.</dd>
      <dt>Warrant</dt><dd><span class="w-cond" style="color:var(--w)">Proved, if a named premise holds</span>: internal operations preserve the sign.</dd>
      <dt>Status</dt><dd>Open (no claim in this paper has been ruled canon yet)</dd>
      <dt>Fastest break</dt><dd>Show a person whose orientation flipped with no outside operation at all.</dd>
    </dl>
  </details>
  <div class="tabs" role="tablist">
    <button class="tab" role="tab" id="t-paper" aria-selected="true" data-tab="paper">The paper</button>
    <button class="tab" role="tab" id="t-ledger" aria-selected="false" data-tab="ledger">The ledger</button>
  </div>

  <div id="tab-paper" role="tabpanel" aria-labelledby="t-paper">
    <div class="paperwrap">
      <article class="prose" id="prose">
        <h1>Grace Necessity</h1>
        <p class="by">Paper I of the Grace series · Theophysics Research Initiative</p>

        <div class="sec"><h2>Where this started</h2><div class="depth">Plain <i class="on"></i><i></i><i></i><i></i></div>
          <p>Every person runs the same experiment sooner or later. We notice something wrong in ourselves, decide to fix it, and try. This paper started with a question about that experiment: can it ever work all the way down?</p>
        </div>

        <div class="sec"><h2>The road was not straight</h2><div class="depth">Plain <i class="on"></i><i></i><i></i><i></i></div>
          <p>We first tried to show that grace works like gravity. The states matched beautifully, and the comparison failed anyway: gravity has no step where the falling thing chooses, and grace does. That failure taught us the rule this paper is built on. A match is only as strong as the moves it preserves, not the states it resembles.</p>
        </div>

        <div class="sec"><h2>The claim</h2><div class="depth">Standard <i class="on"></i><i class="on"></i><i></i><i></i></div>
          <p>A person cannot restore their own orientation from the inside, and restoration that comes from outside never overrides their answer. Awakening is God’s. The response is truly the person’s. Restoration follows only a response that could have gone the other way.</p>
        </div>

        <div class="sec"><h2>The walk</h2><div class="depth">Technical <i class="on"></i><i class="on"></i><i class="on"></i><i></i></div>
          <p><span class="claimtext" data-for="W1">Any quantity preserved by every internal operation stays fixed no matter how many of those operations you apply, so changing it requires an operation from outside.</span><button class="mk w-proved" data-id="W1" type="button" aria-label="Claim W1">W1</button> That much is pure mathematics, and it holds for any system.</p>
          <p>The theological step is a premise, stated openly: <span class="claimtext" data-for="PSIGN">the operations available to a fallen will preserve its orientation.</span><button class="mk w-adm" data-id="PSIGN" type="button" aria-label="Premise P-SIGN">P-SIGN</button> Jeremiah asked it plainly: “Can the Ethiopian change his skin, or the leopard his spots?” (Jer 13:23). Augustine saw the same bondage sixteen centuries ago, and Luther named it in 1525.</p>
          <p>Put the two together and <span class="claimtext" data-for="C81">no person can flip their own sign</span><button class="mk w-cond" data-id="C81" type="button" aria-label="Claim C8.1">C8.1</button>, and <span class="claimtext" data-for="C82">no amount of works performed from inside can do it either</span><button class="mk w-cond" data-id="C82" type="button" aria-label="Claim C8.2">C8.2</button>. “Not of works, lest any man should boast” (Eph 2:9).</p>
          <p>So the move has to come from outside, and here the order matters. <span class="claimtext" data-for="GA">Awakening is God’s act alone</span><button class="mk w-adm" data-id="GA" type="button" aria-label="Claim G-A">G-A</button>. <span class="claimtext" data-for="GR">The awakened person can accept or refuse, and both answers are real</span><button class="mk w-cond" data-id="GR" type="button" aria-label="Claim G-R">G-R</button>, which rests on <span class="claimtext" data-for="FC">a will that could have gone the other way</span><button class="mk w-adm" data-id="FC" type="button" aria-label="Claim FREE-CHOICE">FC</button>. <span class="claimtext" data-for="GG">Restoring growth begins only after acceptance</span><button class="mk w-cond" data-id="GG" type="button" aria-label="Claim G-G">G-G</button>.</p>
          <div class="formal">Formal model: phases <code>−1 →A→ 0 →R→ +1 or −1</code>; growth <code>G</code> is guarded by accepted <code>R</code>. Lean: <code>Grace001Consent.both_responses_permitted</code>, <code>Wall.change_requires_outside_op</code>.</div>
        </div>

        <div class="sec"><h2>Where it reaches doctrine</h2><div class="depth">Formal <i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i></div>
          <p>One bridge passed the hardest test we have. <span class="claimtext" data-for="BRJ">Justification behaves exactly like a reset of standing: declared once, and the same however many times it is applied</span><button class="mk w-proved" data-id="BRJ" type="button" aria-label="Bridge BR-J">BR-J</button>. It matches standing, not the whole person, which is what the doctrine says: sanctification is the growth, and it is its own thing.</p>
          <p>And one bridge failed, and stays on the record: <span class="claimtext" data-for="BRG">gravity and grace share their states but not their moves</span><button class="mk w-fail" data-id="BRG" type="button" aria-label="Bridge BR-G">BR-G</button>.</p>
          <p>The cross enters as a conditional for now. <span class="claimtext" data-for="L5">Within these definitions of justice, mercy, and payment, the judge who pays satisfies both at full strength</span><button class="mk w-cond" data-id="L5" type="button" aria-label="Claim L5">L5</button>. Deriving that only the judge can pay is the next paper’s work.</p>
        </div>

        <div class="sec"><h2>What would kill it, and what we don’t know</h2><div class="depth">Standard <i class="on"></i><i class="on"></i><i></i><i></i></div>
          <p>The paper dies if anyone shows an orientation that flipped with no outside operation at all. The honest blanks: <span class="claimtext" data-for="MB">a rival model, where a person improves without a divine awakening, fits the same definitions</span><button class="mk w-unv" data-id="MB" type="button" aria-label="Rival model B">B</button>, and nothing independent yet decides between them.</p>
        </div>

        <div class="sec"><h2>Where we stand</h2><div class="depth">Plain <i class="on"></i><i></i><i></i><i></i></div>
          <p>We have shown that if the will preserves its orientation, rescue must come from outside, and that a rescue can honor a real answer. We believe the premise, with Scripture and the Church behind it. The gap between those two sentences is the honest measure of this paper.</p>
          <blockquote>“For by grace are ye saved through faith; and that not of yourselves: it is the gift of God.” (Eph 2:8)</blockquote>
        </div>
      </article>

      <aside class="margin" aria-live="polite">
        <div class="sticky" id="slot"><div class="empty">Tap a colored marker in the text. Its card opens here: the claim and its grade on the front, what holds it up on the back.</div></div>
      </aside>
    </div>
  </div>

  <div id="tab-ledger" role="tabpanel" aria-labelledby="t-ledger" hidden>
    <div class="ledger">
      <p class="note">Everything that isn’t prose lives here: every claim with its grade and receipt, the kill conditions, and the review score. The paper never carries these tables.</p>
      <h2>Claims</h2>
      <div class="tablewrap"><table><thead><tr><th>Claim</th><th>Match scope</th><th>Warrant</th><th>Outcome</th><th>Status</th><th>Receipt</th></tr></thead><tbody id="ledger-rows"></tbody></table></div>
      <h2>Kill conditions</h2>
      <div class="tablewrap"><table style="min-width:560px"><thead><tr><th>Condition</th><th>Tried?</th><th>Result</th></tr></thead><tbody>
        <tr><td>An orientation that flips with no outside operation</td><td>Tried in the formal model</td><td>None found; the model is conditional on P-SIGN</td></tr>
        <tr><td>An independent observation that decides Model A over Model B</td><td>Not yet</td><td>Open</td></tr>
        <tr><td>The three-witness test returning a clear verdict</td><td>Run</td><td>Undetermined</td></tr>
      </tbody></table></div>
      <h2>Defense & review score</h2>
      <p class="note">Not run yet for this paper. When it runs, it will be marked as AI-proposed, and evidence will show as its own axis, so strong defenses can never stand in for missing evidence.</p>
    </div>
  </div>
</section>

<!-- LEVEL 4: THE ATOM -->
<section class="view" id="v-atom" aria-live="polite"><div class="atom" id="atom"></div></section>
</main>

<script>
const W = {proved:"Proved", cond:"Proved, if a named premise holds", adm:"Admitted", unv:"Open or undetermined", fail:"Tested and failed"};
const C = {
  W1:{w:"proved", text:"What every internal operation preserves stays fixed; changing it requires an operation from outside.", scope:"Formal, any system", outcome:"Holds", status:"Open", kind:["axioms","arguments"],
      support:{evidence:"None needed: a mathematical result.", proof:"Orbit theorem: an invariant of every internal operation is constant along every orbit.", receipt:"Lean 4, Wall.lean: invariant_preserved, change_requires_outside_op. Rests on no custom axioms."},
      kill:"A counterexample to the theorem as stated (none possible if the proof checks).", up:[], down:["C81","C82"], bridges:"Same pattern as the strong force, thermodynamics, the weak force, and relativity (LawToLaw.lean)."},
  PSIGN:{w:"adm", text:"The operations available to a fallen will preserve its orientation.", scope:"Theological premise", outcome:"Not tested; admitted", status:"Open", kind:["axioms","doctrines"],
      support:{evidence:"Witnesses: Jer 13:23; Augustine; Luther, The Bondage of the Will (1525).", proof:"Admitted, not proved. This is the premise the whole argument rests on.", receipt:"Stated openly as a premise; no physical law is claimed for it."},
      kill:"A well-documented case of self-generated reorientation with no outside cause.", up:[], down:["C81","C82"], bridges:"None claimed."},
  C81:{w:"cond", text:"No person can flip their own sign.", scope:"States and moves (in the model)", outcome:"Holds", status:"Open", kind:["arguments","doctrines"],
      support:{evidence:"The moral witness of Scripture and the Church.", proof:"Follows from W1 given P-SIGN.", receipt:"Lean 4, Wall.lean: works_cannot_flip (conditional on P-SIGN)."},
      kill:"An orientation that flips with no outside operation.", up:["W1","PSIGN"], down:["GA"], bridges:"Tier 1 in the defensible ranking (Oct 25)."},
  C82:{w:"cond", text:"No amount of works performed from inside restores the orientation.", scope:"States and moves (in the model)", outcome:"Holds", status:"Open", kind:["arguments","doctrines"],
      support:{evidence:"Eph 2:8–9.", proof:"Any finite sequence of internal operations preserves the sign (W1 + P-SIGN).", receipt:"Lean 4, Wall.lean; Z3 valid from its own premises."},
      kill:"Works alone producing the flip.", up:["W1","PSIGN"], down:["GA"], bridges:"None."},
  GA:{w:"adm", text:"Awakening is God’s act alone.", scope:"Theological premise", outcome:"Admitted", status:"Open", kind:["doctrines"],
      support:{evidence:"Witnesses: John 6:44; the Reformed and the Arminian traditions both place God’s initiative first.", proof:"Labeled a theological premise, not a discovery (answer to GPT’s second attack).", receipt:"GRACE-001 interface A: only the Spirit may perform it."},
      kill:"Model B winning on independent evidence.", up:["C81","C82"], down:["GR"], bridges:"Calvin and Arminius: located, not settled."},
  GR:{w:"cond", text:"The awakened person can accept or refuse, and both answers are real.", scope:"States and moves (in the model)", outcome:"Holds", status:"Open", kind:["arguments","doctrines"],
      support:{evidence:"Two different outcomes from one identical starting state.", proof:"Holds in the model; actual human freedom is admitted (see FC).", receipt:"Lean 4, Grace001Consent.both_responses_permitted; GRACE-001 interface R."},
      kill:"Showing the response is fixed by the awakening itself.", up:["GA","FC"], down:["GG"], bridges:"None."},
  FC:{w:"adm", text:"A will that could truly have gone the other way.", scope:"Metaphysical premise", outcome:"Admitted", status:"Open", kind:["axioms"],
      support:{evidence:"The universal experience of choosing.", proof:"Admitted, with its basis made explicit (FREE-CHOICE-001).", receipt:"FREE-CHOICE-001: nine checks and nine Lean results pass at their stated scope."},
      kill:"A demonstration that every response is fully determined in advance.", up:[], down:["GR"], bridges:"None."},
  GG:{w:"cond", text:"Restoring growth begins only after acceptance.", scope:"States and moves (in the model)", outcome:"Holds", status:"Open", kind:["doctrines"],
      support:{evidence:"Rom 8:30: called, justified, glorified, in order.", proof:"Growth is refused unless an accepted response came first; the growth rate itself is a chosen placeholder.", receipt:"GRACE-001 interface G; guarded skeleton in Lean."},
      kill:"Restoration that runs without acceptance.", up:["GR"], down:["BRJ"], bridges:"Growth is sanctification, kept separate from justification."},
  BRJ:{w:"proved", text:"Justification behaves exactly like a reset of standing.", scope:"States and moves, on standing only", outcome:"Holds (fails for the whole person, as expected)", status:"Open", kind:["bridges","doctrines"],
      support:{evidence:"The intertwining test passes on the standing question.", proof:"Gated intertwining holds; the inverse works only on the binary-standing view.", receipt:"JUSTIFICATION_RESET_BRIDGE/BRIDGE_REPORT.md (Oct 25)."},
      kill:"A standing state where the reset and justification disagree.", up:["GG"], down:[], bridges:"The first bridge to pass the intertwining test."},
  BRG:{w:"fail", text:"Gravity and grace share their states but not their moves.", scope:"States only", outcome:"Fails as a mechanism", status:"Kept on record", kind:["bridges","laws"],
      support:{evidence:"Gravity has no step where the falling thing chooses; grace does.", proof:"Negative result: the state-level match does not extend to transitions.", receipt:"GravityAndGrace.lean; Law1GeodesicAndRocket.lean."},
      kill:"Already failed; kept so the failure stays visible.", up:[], down:[], bridges:"Rocket and geodesic versions remain candidates at the state level."},
  L5:{w:"cond", text:"Within these definitions, the judge who pays satisfies justice and mercy at full strength.", scope:"Within stated definitions", outcome:"Holds; uniqueness still open", status:"Open", kind:["laws","doctrines"],
      support:{evidence:"Anselm: only humanity owes, only God can pay.", proof:"Holds with “the judge pays” as a hypothesis; deriving it is Law 5 round 2.", receipt:"Lean 4, Law5JusticeMercy.lean: cross_maximizes_both."},
      kill:"Another payer satisfying both conditions in full.", up:[], down:[], bridges:"Law 5 (justice and mercy)."},
  MB:{w:"unv", text:"Rival model: improvement without a divine awakening fits the same definitions.", scope:"Same definitions as the main model", outcome:"Undecided", status:"Open", kind:["arguments"],
      support:{evidence:"No independent data yet decides between the two models.", proof:"Built with identical definitions; the models differ in substance.", receipt:"GRACE-001 rival model B."},
      kill:"Evidence that decides between A and B.", up:[], down:[], bridges:"None."}
};
const LENSES = [["all","Everything"],["axioms","Axioms and premises"],["arguments","Arguments"],["doctrines","Doctrines"],["laws","Laws"],["bridges","Bridges"]];
const POS = {W1:[300,150],PSIGN:[180,250],C81:[330,270],C82:[450,210],GA:[430,330],FC:[200,380],GR:[360,420],GG:[520,430],BRJ:[650,400],BRG:[610,150],L5:[700,280],MB:[540,320]};
const GHOSTS = [["Science argument",820,90],["Time needs three",860,200],["Master equation",800,460],["Five concessions",880,350],["Truth series",760,520],["Ten laws",70,90],["Logos papers",90,480]];
let lens="all", current=null;

const $ = s=>document.querySelector(s);
const esc = s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const label = id=>({W1:"W1",PSIGN:"P-SIGN",C81:"C8.1",C82:"C8.2",GA:"G-A",GR:"G-R",FC:"FREE-CHOICE",GG:"G-G",BRJ:"BR-J",BRG:"BR-G",L5:"L5",MB:"Model B"}[id]||id);

function drawGraph(){
  const s=$("#graph"); let h=`<path class="hull" d="M140 110 Q420 60 740 120 Q790 300 700 470 Q430 500 150 430 Q90 260 140 110Z" data-go="map" tabindex="0" role="button" aria-label="Open the Grace series map"/>
  <text class="hull-label" x="160" y="104" data-go="map">The Grace series</text>`;
  for(const [id,c] of Object.entries(C)) for(const d of c.down){ if(!POS[d]) continue; h+=`<line class="edge" x1="${POS[id][0]}" y1="${POS[id][1]}" x2="${POS[d][0]}" y2="${POS[d][1]}"/>`; }
  h+=`<line class="edge fail" x1="${POS.BRG[0]}" y1="${POS.BRG[1]}" x2="${POS.W1[0]}" y2="${POS.W1[1]}"/>`;
  for(const [n,x,y] of GHOSTS) h+=`<g class="ghost"><circle cx="${x}" cy="${y}" r="9"/><text x="${x+14}" y="${y+4}">${n}</text></g>`;
  for(const [id,c] of Object.entries(C)){
    const on = lens==="all"||c.kind.includes(lens);
    h+=`<g class="gnode w-${c.w}${on?"":" dim"}" data-atom="${id}" tabindex="0" role="button" aria-label="${esc(label(id)+": "+c.text)}"><circle cx="${POS[id][0]}" cy="${POS[id][1]}" r="11"/><text x="${POS[id][0]+16}" y="${POS[id][1]+4}">${label(id)}</text></g>`;
  }
  s.innerHTML=h;
}
function drawLenses(){
  $("#lenses").innerHTML = LENSES.map(([k,n])=>`<button class="lens" type="button" data-lens="${k}" aria-pressed="${lens===k}">${n}</button>`).join("");
}
function drawSpine(){
  const groups=[["The ground",["W1","PSIGN"]],["What follows",["C81","C82"]],["The rescue, in order",["GA","GR","FC","GG"]],["Where it meets doctrine",["BRJ","L5"]],["Kept on the record",["BRG","MB"]]];
  $("#spine").innerHTML = groups.map(([t,ids])=>`<div class="step w-${C[ids[0]].w}"><h3>${t}</h3>${ids.map(id=>`<button class="mcard w-${C[id].w}" type="button" data-atom="${id}"><b>${esc(C[id].text)}</b><span>${label(id)} · ${W[C[id].w]}</span></button>`).join("")}</div>`).join("");
}
function drawLedger(){
  $("#ledger-rows").innerHTML = Object.entries(C).map(([id,c])=>`<tr class="w-${c.w}"><td><button class="rowlink" type="button" data-atom="${id}">${label(id)}: ${esc(c.text)}</button></td><td>${esc(c.scope)}</td><td><span class="wv">${W[c.w]}</span></td><td>${esc(c.outcome)}</td><td>${esc(c.status)}</td><td>${esc(c.support.receipt)}</td></tr>`).join("");
}
function card(id){
  const c=C[id]; current=id;
  document.querySelectorAll(".claimtext").forEach(e=>e.classList.toggle("lit",e.dataset.for===id));
  $("#slot").innerHTML = `<div class="flip w-${c.w}" id="flip"><div class="flip-in">
    <div class="face"><div class="cid">${label(id)}</div><div class="ctext">${esc(c.text)}</div>
      <dl class="grade"><dt>Match scope</dt><dd>${esc(c.scope)}</dd><dt>Warrant</dt><dd class="wv">${W[c.w]}</dd><dt>Outcome</dt><dd>${esc(c.outcome)}</dd><dt>Status</dt><dd>${esc(c.status)}</dd></dl>
      <div class="cbtns"><button class="cbtn" type="button" data-turn>Turn it over</button><button class="cbtn primary" type="button" data-atom="${id}">Open the claim</button></div></div>
    <div class="back"><h4>Evidence</h4><p>${esc(c.support.evidence)}</p><h4>Proof</h4><p>${esc(c.support.proof)}</p><h4>Receipt</h4><p>${esc(c.support.receipt)}</p>
      <div class="cbtns" style="margin-top:12px"><button class="cbtn" type="button" data-turn>Turn it back</button><button class="cbtn primary" type="button" data-atom="${id}">Open the claim</button></div></div>
  </div></div>`;
}
function atom(id){
  const c=C[id]; const lk=ids=>ids.length?ids.map(x=>`<button class="alink w-${C[x].w}" type="button" data-atom="${x}">${label(x)}: ${esc(C[x].text)}</button>`).join(""):`<span style="color:var(--muted)">Nothing yet.</span>`;
  $("#atom").innerHTML = `<div class="id">${label(id)} · Grace series · Paper I</div>
    <h1 class="w-${c.w}">${esc(c.text)}</h1>
    <div class="chips"><span class="chip w w-${c.w}">${W[c.w]}</span><span class="chip">Match scope <b>${esc(c.scope)}</b></span><span class="chip">Outcome <b>${esc(c.outcome)}</b></span><span class="chip">Status <b>${esc(c.status)}</b></span></div>
    <div class="asec"><h2>Its path</h2><p>Rests on:</p><div class="links">${lk(c.up)}</div><p style="margin-top:12px">Holds up:</p><div class="links">${lk(c.down)}</div></div>
    <div class="asec"><h2>What holds it up</h2><p><b>Evidence.</b> ${esc(c.support.evidence)}</p><p><b>Proof.</b> ${esc(c.support.proof)}</p><p><b>Receipt.</b> ${esc(c.support.receipt)}</p></div>
    <div class="asec"><h2>What would break it</h2><p>${esc(c.kill)}</p></div>
    <div class="asec"><h2>Bridges and neighbors</h2><p>${esc(c.bridges)}</p></div>
    <div class="asec"><button class="ctx" type="button" data-context="${id}">Read it in the paper</button></div>`;
}
const CRUMBS = {
  graph:[["graph","All claims"]],
  map:[["graph","All claims"],["map","Grace series"]],
  paper:[["graph","All claims"],["map","Grace series"],["paper","Paper I: Grace Necessity"]],
};
function show(v,id){
  document.querySelectorAll(".view").forEach(e=>e.classList.toggle("on",e.id==="v-"+v));
  let cr = v==="atom" ? [...CRUMBS.paper,["atom-"+id,label(id)]] : CRUMBS[v];
  $("#crumbs").innerHTML = cr.map(([k,n],i)=> i===cr.length-1?`<span class="here" aria-current="page">${esc(n)}</span>`:`<a href="#${k}">${esc(n)}</a><span class="sep">›</span>`).join("");
  if(v==="atom") atom(id);
  window.scrollTo(0,0);
}
function route(){
  const h=location.hash.slice(1)||"graph";
  if(h.startsWith("atom-") && C[h.slice(5)]) return show("atom",h.slice(5));
  show(["graph","map","paper"].includes(h)?h:"graph");
}
document.addEventListener("click",e=>{
  const t=e.target.closest("[data-lens],[data-atom],[data-go],[data-turn],[data-tab],[data-context],.mk");
  if(!t) return;
  if(t.classList.contains("mk")){ card(t.dataset.id); return; }
  if(t.dataset.lens){ lens=t.dataset.lens; drawLenses(); drawGraph(); return; }
  if(t.dataset.atom){ location.hash="atom-"+t.dataset.atom; return; }
  if(t.dataset.go){ location.hash=t.dataset.go; return; }
  if(t.hasAttribute("data-turn")){ $("#flip").classList.toggle("over"); return; }
  if(t.dataset.tab){ const p=t.dataset.tab==="paper"; $("#t-paper").setAttribute("aria-selected",p); $("#t-ledger").setAttribute("aria-selected",!p); $("#tab-paper").hidden=!p; $("#tab-ledger").hidden=p; return; }
  if(t.dataset.context){ const id=t.dataset.context; location.hash="paper"; setTimeout(()=>{ $("#t-paper").click(); card(id); const el=document.querySelector(`.claimtext[data-for="${id}"]`); if(el) el.scrollIntoView({block:"center",behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth"}); },30); }
