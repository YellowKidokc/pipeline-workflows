import os

def fix_html_template(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # Check if doctype already present
    if not content.strip().startswith("<!doctype html>"):
        # Add doctype and head
        head_prefix = '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n'
        content = head_prefix + content

    # Check for body tags
    if "<body" not in content:
        # replace <div class="wrap"> with </head>\n<body>\n<div class="wrap">
        content = content.replace('<div class="wrap">', '</head>\n<body>\n<div class="wrap">')

    # Check for closing tags
    if not content.strip().endswith("</html>"):
        content = content.rstrip() + "\n</body>\n</html>\n"

    # Now let's inject support for data script tag if not present
    if 'id="matrix-data"' not in content:
        # Put empty placeholder right before </head> or right before <script>
        placeholder = '\n<script id="matrix-data" type="application/json"></script>\n'
        content = content.replace('<script>', placeholder + '<script>')

    # Now check script injection handling
    hook = '/* ---------- deterministic demo data ---------- */'
    injected_handler = """/* ---------- real data injection hook ---------- */
  var INJECTED = null;
  var dataEl = document.getElementById("matrix-data");
  if (dataEl && dataEl.textContent.trim()) {
    try { INJECTED = JSON.parse(dataEl.textContent); } catch(e) { console.error("Error parsing injected matrix data", e); }
  }
"""
    if '/* ---------- real data injection hook ---------- */' not in content:
        content = content.replace(hook, injected_handler + "\n  " + hook)

    # In the demo banner and paper selection:
    # Look for: var picks=[
    # and title setting
    setup_code = """
  if (INJECTED) {
    if (INJECTED.title) {
      document.getElementById("paperTitle").textContent = INJECTED.title;
    }
    var demoSpan = document.querySelector(".demo");
    if (demoSpan) {
      demoSpan.textContent = INJECTED.status_badge || "REAL RUN · Statistics computed from corpus";
      demoSpan.style.borderColor = "var(--s1)";
      demoSpan.style.color = "var(--s1)";
      demoSpan.style.borderStyle = "solid";
    }
    if (INJECTED.sub) {
      var subP = document.querySelector("header.top p.sub");
      if (subP) subP.textContent = INJECTED.sub;
    }
    // If multiple papers provided, add selector
    if (INJECTED.papers && INJECTED.papers.length > 1) {
      var headerTop = document.querySelector("header.top");
      var selWrap = document.createElement("div");
      selWrap.style.cssText = "display:flex;align-items:center;gap:10px;margin-top:6px;";
      selWrap.innerHTML = '<span class="ctl-label">Select Paper:</span><select id="paperSelector" style="padding:5px 9px;border:1px solid var(--axis);border-radius:4px;background:var(--surface);color:var(--ink);font-size:13px;max-width:100%"></select>';
      headerTop.appendChild(selWrap);
      var pSel = selWrap.querySelector("#paperSelector");
      INJECTED.papers.forEach(function(p, idx) {
        var opt = document.createElement("option");
        opt.value = idx;
        opt.textContent = p.title + " (" + (p.word_count || 0).toLocaleString() + " words)";
        pSel.appendChild(opt);
      });
      pSel.addEventListener("change", function(e) {
        var chosen = INJECTED.papers[parseInt(e.target.value, 10)];
        if (chosen) {
          switchPaper(chosen);
        }
      });
    }
  }
"""
    # Put setup_code right after document.getElementById("counts").innerHTML = ...
    target_counts = 'document.getElementById("counts").innerHTML='
    if 'switchPaper' not in content:
        # Add switchPaper function and setup
        switch_func = """
  function switchPaper(p) {
    document.getElementById("paperTitle").textContent = p.title;
    if (p.metrics && p.metrics.length) {
      METRICS = p.metrics;
      N = METRICS.length;
    }
    if (p.fams && p.fams.length) {
      FAM = p.fams;
    }
    if (p.counts_html) {
      document.getElementById("counts").innerHTML = p.counts_html;
    }
    all();
  }
"""
        idx = content.find(target_counts)
        if idx != -1:
            end_line = content.find(';', idx)
            content = content[:end_line+1] + switch_func + setup_code + content[end_line+1:]

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Fixed {filepath} successfully!")

fix_html_template(r"D:\GitHub\pipeline-workflows\FOLDER_SNAPSHOT\examples\Paper_Information_Matrix.html")
fix_html_template(r"D:\GitHub\pipeline-workflows\FOLDER_SNAPSHOT\examples\STATISTICS_MATRIX_PROTOTYPE.html")
