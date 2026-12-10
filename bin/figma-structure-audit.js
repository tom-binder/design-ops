// design-ops · figma-structure-audit.js – READ-ONLY structure audit (rubric component-architecture KA11–KA13, presentation PR4/PR10)
// Run via the Figma MCP tool use_figma (pass the code as `code`). Changes nothing.
// Checks per page:
//   overlapTop     – components/frames on the page (or inside sections) overlap each other    (KA13)
//   noAutoLayout   – frames without Auto Layout with ≥ 2 visible children                      (KA11)
//   absoluteChild  – children with absolute position in Auto Layout frames                      (KA11)
//   overlapInside  – overlapping siblings in frames without Auto Layout                         (KA13)
//   overrides      – instances with overrides other than content (text, properties)            (KA12 override quote)
//   gridOff        – slide children outside the grid (SLIDE_PAGES only)                         (PR10)
//   fixedWidth     – children in Auto Layout frames with fixed width (FIXED instead of FILL/HUG) (KA11, FB-009.5)
//                    excluded: ≤ FIXED_MIN px (icons, avatars, icon buttons), shapes, icons, overlays, variants in a set
//   instanceDepth  – instances nested deeper than MAX_DEPTH levels (build stage 1, FB-009.3)
// Intended and not reported (FB-007.2/.3):
//   overlays (ALLOW_ABSOLUTE), accent lines ≤ THIN px, overlay frames (one content + overlays), icons/bars made of plain shapes,
//   slide frames on SLIDE_PAGES (grid check instead), width/height from FILL/HUG or equal to the main component,
//   sizing modes and text content. Colour via variable/style only counts in the quote "inklVariable", not in "strict".
// Output: metrics per page + examples (path · detail). One cause = one hit (deduplicated).
// Page names: canonical English, German aliases accepted (knowledge/identifiers.md). Missing pages are reported, not fatal.

const PAGE_NAMES = ["Components", "Screens"];      // add "Presentation" (or "Präsentation") if needed
const SLIDE_PAGES = ["Presentation", "Präsentation"];   // top-level frames = slides (canvas without Auto Layout)
const GRID = { marginX: 96, allowedY: [] };        // slide grid; allowedY empty = do not check y (e.g. [44, 88, 172, 1024])
// layer-name patterns incl. German aliases (menü, akzent, linie, verbindung) for files created before 1.0.0
const ALLOW_ABSOLUTE = /scrim|overlay|drawer|dialog|sheet|tooltip|badge|toast|popover|menü|menu|dropdown|marker|akzent|accent|linie|line|verbindung|connector/i;
const ALLOWED_OVERRIDES = new Set(["characters", "componentProperties", "name", "text", "textStyleId", "fontName", "exposedInstances",
  "styledTextSegments", "primaryAxisSizingMode", "counterAxisSizingMode"]);
const PAINT_FIELDS = new Set(["fills", "strokes"]);
const SHAPES = new Set(["VECTOR", "BOOLEAN_OPERATION", "RECTANGLE", "ELLIPSE", "LINE", "STAR", "POLYGON"]);
const ICON_NAME = /(^|\/)icons?\//i;
const THIN = 4;          // px – thinner children may be absolute (accent lines)
const TOL = 0.5;         // px – tolerance for size and grid comparison
const MAX_EX = 8;
const FIXED_MIN = 48;   // px – fixed width allowed up to here (icons, avatars, icon buttons, checkboxes)
const MAX_DEPTH = 3;    // build stage 1: Screen › Molecule › Atom › Icon; stage 2 (templates, organisms, screen sets) e.g. 5
const MIN_OVERLAP = 2;   // px² – ignore below this value (rounding)

const box = n => n.absoluteBoundingBox;
const area = (a, b) => { if (!a || !b) return 0; const w = Math.min(a.x + a.width, b.x + b.width) - Math.max(a.x, b.x); const h = Math.min(a.y + a.height, b.y + b.height) - Math.max(a.y, b.y); return w > 0 && h > 0 ? w * h : 0; };
const contains = (a, b) => a && b && a.x <= b.x && a.y <= b.y && a.x + a.width >= b.x + b.width && a.y + a.height >= b.y + b.height;
// report only the first level that is too deep, not all below it
const insideInstanceDeeper = n => { let d = 0; for (let p = n.parent; p && p.type !== "PAGE"; p = p.parent) if (p.type === "INSTANCE") d++; return d > MAX_DEPTH; };
const insideInstance = n => { let p = n.parent; while (p && p.type !== "PAGE") { if (p.type === "INSTANCE") return true; p = p.parent; } return false; };
// path = top frame of the page (slide or "set · variant") + the last 3 levels
const path = n => {
  const chain = []; let c = n;
  while (c && c.type !== "PAGE") { if (c.type !== "SECTION") chain.unshift(c.name); c = c.parent; }
  let top = 1; let head = chain[0];
  for (let p = n; p && p.type !== "PAGE"; p = p.parent) if (p.type === "COMPONENT_SET" && chain.length > 1) { head = chain[0] + " · " + chain[1]; top = 2; }
  const rest = chain.slice(top);
  return [head, ...(rest.length > 3 ? ["…", ...rest.slice(-3)] : rest)].filter(Boolean).join(" › ");
};
const isSlide = (n, slidePage) => slidePage && n.type === "FRAME" && (n.parent.type === "PAGE" || (n.parent.type === "SECTION" && n.parent.parent.type === "PAGE"));
const thin = c => c.width <= THIN || c.height <= THIN;
const allowedAbs = c => ALLOW_ABSOLUTE.test(c.name) || thin(c);
const shapeOnly = kids => kids.every(c => SHAPES.has(c.type) || (c.type === "FRAME" && !c.children.length));
const iconName = n => ICON_NAME.test(n.name) || (n.parent && n.parent.type === "COMPONENT_SET" && ICON_NAME.test(n.parent.name));
const overlayFrame = kids => kids.filter(c => !allowedAbs(c)).length <= 1;
const fixedW = c => c.layoutSizingHorizontal === "FIXED" && c.layoutPositioning !== "ABSOLUTE" && c.width > FIXED_MIN
  && !SHAPES.has(c.type) && !iconName(c) && !allowedAbs(c) && c.type !== "COMPONENT" && c.type !== "COMPONENT_SET";  // main component width = specification
const depth = n => { let d = 0; for (let p = n.parent; p && p.type !== "PAGE"; p = p.parent) if (p.type === "INSTANCE") d++; return d; };
const bound = (t, f) => { const p = t[f]; return t[f === "fills" ? "fillStyleId" : "strokeStyleId"] || (Array.isArray(p) && p.length && p.every(x => x.boundVariables && x.boundVariables.color)); };

function overlaps(nodes) {
  const res = []; const vis = nodes.filter(n => n.visible !== false && box(n));
  for (let i = 0; i < vis.length; i++) for (let j = i + 1; j < vis.length; j++) {
    const a = box(vis[i]), b = box(vis[j]);
    if (area(a, b) > MIN_OVERLAP && !contains(a, b) && !contains(b, a)) res.push(vis[i].name + " ⟷ " + vis[j].name + " (" + Math.round(area(a, b)) + " px²)");
  }
  return res;
}

// classify an instance's override fields: { strict: [...], token: [...] } as "field (node)"
async function classify(inst) {
  const strict = [], token = [];
  let main = null;
  try { main = await inst.getMainComponentAsync(); } catch (e) {}
  for (const o of inst.overrides || []) {
    let t = null; try { t = await figma.getNodeByIdAsync(o.id); } catch (e) {}
    const who = t && t.id !== inst.id ? " (" + t.name + ")" : "";
    let ref = null;
    if (t && t.id === inst.id) ref = main;
    else { try { ref = await figma.getNodeByIdAsync(o.id.split(";").pop()); } catch (e) {} }
    for (const f of o.overriddenFields || []) {
      if (ALLOWED_OVERRIDES.has(f)) continue;
      if ((f === "width" || f === "height") && t) {
        const sizing = f === "width" ? t.layoutSizingHorizontal : t.layoutSizingVertical;
        if (sizing && sizing !== "FIXED") continue;                          // FILL/HUG – follows the layout
        if (ref && Math.abs(ref[f] - t[f]) <= TOL) continue;                 // equal to the main component
      }
      if (PAINT_FIELDS.has(f) && t && bound(t, f)) { token.push(f + "·Variable" + who); continue; }
      strict.push(f + who);
    }
  }
  return { strict: [...new Set(strict)], token: [...new Set(token)] };
}

const report = [];
for (const name of PAGE_NAMES) {
  const page = figma.root.children.find(p => p.name === name);
  if (!page) { report.push({ page: name, error: "page missing" }); continue; }
  await page.loadAsync();
  const slidePage = SLIDE_PAGES.includes(name);
  const r = { overlapTop: [], noAutoLayout: [], absoluteChild: [], overlapInside: [], overrides: [], gridOff: [], fixedWidth: [], instanceDepth: [], inAutoLayout: 0, maxDepth: 0, instances: 0, withToken: 0, felder: {} };
  // top level and section contents
  r.overlapTop.push(...overlaps(page.children));
  for (const s of page.children.filter(c => c.type === "SECTION")) r.overlapTop.push(...overlaps(s.children).map(x => s.name + ": " + x));
  const seen = new Set();
  const all = page.findAll(() => true);
  for (const n of all) {
    if (n.visible === false) continue;
    const k = n.id.split(";").pop();
    // KA11/KA13 – layout
    if ((n.type === "FRAME" || n.type === "COMPONENT") && !insideInstance(n) && "children" in n) {
      const kids = n.children.filter(c => c.visible !== false);
      if (n.layoutMode === "NONE" && kids.length >= 2 && !ALLOW_ABSOLUTE.test(n.name)) {
        const slide = isSlide(n, slidePage);
        const skip = slide || overlayFrame(kids) || shapeOnly(kids) || iconName(n);
        if (!skip && !seen.has("nal" + k)) { seen.add("nal" + k); r.noAutoLayout.push(path(n) + " · " + kids.length + " children"); }
        if (!overlayFrame(kids) && !shapeOnly(kids)) {
          const ov = overlaps(kids.filter(c => !allowedAbs(c)));
          if (ov.length && !seen.has("ovi" + k)) { seen.add("ovi" + k); r.overlapInside.push(path(n) + " · " + ov[0] + (ov.length > 1 ? " (+" + (ov.length - 1) + ")" : "")); }
        }
        // PR10 – slide grid
        if (slide) for (const c of kids) {
          if (ALLOW_ABSOLUTE.test(c.name)) continue;
          const xOk = Math.abs(c.x - GRID.marginX) <= TOL || Math.abs(c.x) <= TOL || Math.abs(c.x + c.width / 2 - n.width / 2) <= TOL;
          const yOk = !GRID.allowedY.length || Math.abs(c.y) <= TOL || GRID.allowedY.some(y => Math.abs(c.y - y) <= TOL);
          if (!xOk || !yOk) r.gridOff.push(path(c) + " · x " + Math.round(c.x) + ", y " + Math.round(c.y));
        }
      }
      if (n.layoutMode && n.layoutMode !== "NONE") for (const c of kids) {
        if (c.layoutPositioning === "ABSOLUTE" && !allowedAbs(c)) r.absoluteChild.push(path(c));
        else if (n.type !== "COMPONENT_SET") { r.inAutoLayout++; if (fixedW(c) && !seen.has("fw" + c.id)) { seen.add("fw" + c.id); r.fixedWidth.push(path(c) + " · " + Math.round(c.width) + " px"); } }
      }
    }
    // build stage – nesting depth of instances
    if (n.type === "INSTANCE") { const d = depth(n) + 1; if (d > r.maxDepth) r.maxDepth = d; if (d > MAX_DEPTH && !insideInstanceDeeper(n)) r.instanceDepth.push(path(n) + " · depth " + d); }
    // KA12 – overrides on instances (outermost instances only)
    if (n.type === "INSTANCE" && !insideInstance(n)) {
      r.instances++;
      let c = { strict: [], token: [] };
      try { c = await classify(n); } catch (e) {}
      for (const f of [...c.strict, ...c.token]) { const key = f.split(" (")[0]; r.felder[key] = (r.felder[key] || 0) + 1; }
      if (c.strict.length) r.overrides.push(path(n) + " · " + c.strict.join(", "));
      if (c.strict.length || c.token.length) r.withToken++;
    }
  }
  const pct = x => r.instances ? Math.round(x / r.instances * 100) + " %" : "–";
  const out = { page: name, instances: r.instances, overrideQuote: pct(r.overrides.length), overrideQuoteInklVariable: pct(r.withToken), overrideFelder: r.felder,
    fixedWidthQuote: r.inAutoLayout ? Math.round(r.fixedWidth.length / r.inAutoLayout * 100) + " %" : "–", maxInstanceDepth: r.maxDepth };
  for (const c of ["overlapTop", "noAutoLayout", "absoluteChild", "overlapInside", "overrides", "fixedWidth", "instanceDepth", ...(slidePage ? ["gridOff"] : [])]) out[c] = { n: r[c].length, ex: r[c].slice(0, MAX_EX) };
  report.push(out);
}
return report;
