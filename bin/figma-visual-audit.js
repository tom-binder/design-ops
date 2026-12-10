// design-ops · figma-visual-audit.js – READ-ONLY audit for the rubric "Visual quality" (V1–V10)
// Run via the Figma MCP tool use_figma (pass the code of this file as `code`). Changes nothing.
// Configuration: ROOT_IDS empty = all variants of all component sets on PAGE_NAME; otherwise a list of node IDs.
// Output: metrics per screen + up to MAX_EX examples per category (path › name · value).
// Values from instance sublayers are deduplicated via the last ID component (one cause = one hit).
// Plausibility: `nodes` per screen must be > 50. If findAll returns only 1 node (temporary Figma state), run again.
// Heuristics (line length, truncation) are estimates – confirm hits in the screenshot before they become findings.

const PAGE_NAME = "Screens";
const ROOT_IDS = [];            // e.g. ["65:3410", "64:105"]
const SCALE = [0, 2, 4, 8, 12, 16, 24, 32, 48, 64];   // from DESIGN.md → Spacing (adjust)
const MIN_FONT = 12;            // smallest allowed font size
const MAX_CHARS_PER_LINE = 95;  // readability of body text
const ALIGN_TOL = 4;            // offset 1..ALIGN_TOL px counts as misalignment
const MAX_EX = 5;

const page = figma.root.children.find(p => p.name === PAGE_NAME);
await page.loadAsync();
let roots = [];
if (ROOT_IDS.length) { for (const id of ROOT_IDS) { const n = await figma.getNodeByIdAsync(id); if (n) roots.push(n); } }
else { for (const n of page.children) { if (n.type === "COMPONENT_SET") roots.push(...n.children); else if (n.type === "COMPONENT" || n.type === "FRAME") roots.push(n); } }

const key = n => n.id.split(";").pop();
const visible = n => { let p = n; while (p && p.type !== "PAGE") { if (p.visible === false) return false; p = p.parent; } return true; };
const path = (n, root) => { const parts = []; let p = n; while (p && p.id !== root.id && parts.length < 4) { parts.unshift(p.name); p = p.parent; } return parts.join(" › "); };
const box = n => n.absoluteBoundingBox;

const report = [];
for (const root of roots) {
  const seen = new Set(); const r = { screen: (root.parent && root.parent.type === "COMPONENT_SET" ? root.parent.name + " / " : "") + root.name, id: root.id,
    offScale: [], unbound: [], misaligned: [], noStyle: [], small: [], longLines: [], clipped: [], truncated: [], hardColors: [] };
  const add = (cat, n, val) => { const k = cat + key(n); if (seen.has(k)) return; seen.add(k); r[cat].push(path(n, root) + (val !== undefined ? " · " + val : "")); };
  let all = [];
  try { all = root.findAll(() => true); } catch (e) { r.error = String(e); }
  r.nodes = all.length;
  for (const n of all) {
    if (!visible(n)) continue;
    // V2 spacing
    if ("layoutMode" in n && n.layoutMode && n.layoutMode !== "NONE") {
      const bv = n.boundVariables || {};
      for (const prop of ["itemSpacing", "paddingTop", "paddingBottom", "paddingLeft", "paddingRight"]) {
        const v = n[prop]; if (typeof v !== "number" || v <= 0) continue;
        if (!SCALE.includes(Math.round(v))) add("offScale", n, prop + "=" + v);
        else if (!bv[prop]) add("unbound", n, prop + "=" + v);
      }
    }
    // V1 alignment: compare sibling rows with the same child count (tables, lists) column by column
    if ("children" in n && n.children.length >= 3) {
      const rows = n.children.filter(c => c.visible && "children" in c && c.children.length >= 2);
      if (rows.length >= 3) {
        const cnt = rows[0].children.length;
        if (rows.every(rw => rw.children.length === cnt)) {
          for (let i = 0; i < cnt; i++) {
            const xs = rows.map(rw => rw.children[i]).filter(c => c.visible && box(c)).map(c => Math.round(box(c).x));
            const spread = Math.max(...xs) - Math.min(...xs);
            if (spread > 0 && spread <= ALIGN_TOL) add("misaligned", rows[0].children[i], "column " + (i + 1) + " offset " + spread + " px");
          }
        }
      }
    }
    if (n.type === "TEXT" && n.characters.trim()) {
      // V5 typography
      if (!n.textStyleId || n.textStyleId === figma.mixed) add("noStyle", n, JSON.stringify(n.characters.slice(0, 30)));
      const fs = n.fontSize === figma.mixed ? MIN_FONT : n.fontSize;
      if (fs < MIN_FONT) add("small", n, fs + " px");
      const b = box(n);
      if (b) {
        const charsPerLine = b.width / (fs * 0.5);
        const lines = b.height / (fs * 1.4);
        if (lines >= 2 && charsPerLine > MAX_CHARS_PER_LINE) add("longLines", n, Math.round(charsPerLine) + " chars/line");
        // V6 overflow: text extends beyond a clipping ancestor
        let p = n.parent;
        while (p && p.type !== "PAGE") {
          if (p.clipsContent && box(p)) { const pb = box(p); if (b.x + b.width > pb.x + pb.width + 0.5 || b.y + b.height > pb.y + pb.height + 0.5) add("clipped", n, JSON.stringify(n.characters.slice(0, 30))); break; }
          p = p.parent;
        }
        // V6 truncation: ellipsis active and text longer than the space (estimate)
        if (n.textTruncation === "ENDING") { const cap = (b.width / (fs * 0.5)) * (n.maxLines || 1); if (n.characters.length > 12 && n.characters.length > cap * 0.95) add("truncated", n, JSON.stringify(n.characters.slice(0, 40))); }
      }
    }
    // V8 colour: visible solid fill without variable
    if ("fills" in n && Array.isArray(n.fills)) {
      for (const f of n.fills) if (f.type === "SOLID" && f.visible !== false && !(f.boundVariables && f.boundVariables.color)) { add("hardColors", n, "#" + [f.color.r, f.color.g, f.color.b].map(x => Math.round(x * 255).toString(16).padStart(2, "0")).join("")); break; }
    }
  }
  const out = { screen: r.screen, id: r.id, nodes: r.nodes };
  for (const cat of ["offScale", "unbound", "misaligned", "noStyle", "small", "longLines", "clipped", "truncated", "hardColors"]) out[cat] = { n: r[cat].length, ex: r[cat].slice(0, MAX_EX) };
  if (r.error) out.error = r.error;
  report.push(out);
}
return report;
