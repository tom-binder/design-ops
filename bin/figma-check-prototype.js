// design-ops · figma-check-prototype.js – READ-ONLY check of the slide chain (rubric presentation.md PR1)
// Run via use_figma. Changes nothing. Mandatory after every change to slides (added, deleted, reordered).
// Slides = frames on the presentation page (also inside sections). Order: leading number in the name ("03 …"), otherwise position (y, then x).
// Mandatory navigation counts ONLY reactions of the slide itself (FB-007.1):
//   forward = click or key from NEXT_KEYS → exactly the next slide (last slide: nothing or – LOOP_TO_START – the first)
//   back    = key from PREV_KEYS → previous slide (or action "Back"), if BACK = true
// Links on child nodes (step bar, cards …) are intended jumps: info only under `links`, no effect on ok.
// Result "ok: true" only if there is no gap, no wrong target, no unreachable slide and no duplicate/missing number.
// Page names: canonical "Presentation", German alias "Präsentation" (knowledge/identifiers.md).

const PAGE_NAMES = ["Presentation", "Präsentation"];   // first match wins
const BACK = true;
const LOOP_TO_START = true;              // last slide may point to the first
const NEXT_KEYS = [39, 32, 34];          // →, space, page down
const PREV_KEYS = [37, 33];              // ←, page up
const MAX_LINKS = 30;

const page = figma.root.children.find(p => PAGE_NAMES.includes(p.name));
if (!page) return { ok: false, error: "Page missing: " + PAGE_NAMES.join(" / ") };
await page.loadAsync();
let slides = [];
for (const c of page.children) {
  if (c.type === "FRAME") slides.push(c);
  if (c.type === "SECTION") slides.push(...c.children.filter(x => x.type === "FRAME"));
}
const num = s => { const m = s.name.match(/^\s*(\d+)/); return m ? parseInt(m[1], 10) : null; };
const numbered = slides.every(s => num(s) !== null);
slides.sort((a, b) => numbered ? num(a) - num(b) : (a.absoluteBoundingBox.y - b.absoluteBoundingBox.y) || (a.absoluteBoundingBox.x - b.absoluteBoundingBox.x));

const acts = r => r.actions || (r.action ? [r.action] : []);
const nav = n => {
  const out = [];
  for (const r of n.reactions || []) {
    const trig = r.trigger && r.trigger.type, keys = (r.trigger && r.trigger.keyCodes) || [];
    for (const a of acts(r)) {
      if (a && a.type === "BACK") out.push({ back: true, trig, keys });
      else if (a && a.type === "NODE" && a.destinationId) out.push({ to: a.destinationId, trig, keys });
    }
  }
  return out;
};
const isNext = x => !x.back && (x.trig === "ON_CLICK" || (x.trig === "ON_KEY_DOWN" && x.keys.some(k => NEXT_KEYS.includes(k))));
const isPrev = x => x.trig === "ON_KEY_DOWN" && x.keys.some(k => PREV_KEYS.includes(k));
const hasKey = (t, k) => t.some(x => x.trig === "ON_KEY_DOWN" && x.keys.includes(k));

const idx = new Map(slides.map((s, i) => [s.id, i]));
const label = j => `#${j + 1} "${slides[j].name}"`;
const jump = (i, j) => `${label(j)}` + (Math.abs(j - i) > 1 ? ` (skips ${Math.abs(j - i) - 1})` : "");
const incoming = new Set();
const problems = [], hinweise = [], links = [], navProFolie = [];
slides.forEach((s, i) => {
  const t = nav(s), next = slides[i + 1], prev = slides[i - 1], last = i === slides.length - 1;
  const nexts = t.filter(isNext), prevs = t.filter(isPrev);
  nexts.forEach(x => { const j = idx.get(x.to); if (j !== undefined && j > i) incoming.add(x.to); });
  if (next && !nexts.some(x => x.to === next.id)) problems.push(`${label(i)}: no way to the next slide "${next.name}" (click/→/space on the slide)`);
  for (const x of nexts) {
    const j = idx.get(x.to);
    const allowed = (next && x.to === next.id) || (last && LOOP_TO_START && j === 0);
    if (j === undefined) problems.push(`${label(i)}: forward navigation to a target outside the slides (${x.to})`);
    else if (!allowed) problems.push(`${label(i)}: forward navigation jumps to ${jump(i, j)}`);
  }
  if (BACK && prev && !prevs.some(x => x.back || x.to === prev.id)) problems.push(`${label(i)}: no way back to "${prev.name}" (← on the slide)`);
  for (const x of prevs) { const j = idx.get(x.to); if (!x.back && j !== undefined && j !== i - 1) problems.push(`${label(i)}: back navigation jumps to ${jump(i, j)}`); }
  // Triggers per slide – gaps reported as hints (e.g. click present, → missing)
  const z = { klick: nexts.filter(x => x.trig === "ON_CLICK").length, rechts: +hasKey(t, 39), leer: +hasKey(t, 32), links: +hasKey(t, 37) };
  navProFolie.push(`${label(i)}: click ${z.klick} · → ${z.rechts} · space ${z.leer} · ← ${z.links}`);
  const fehlt = [];
  if (next) { if (!z.klick) fehlt.push("click"); if (!z.rechts) fehlt.push("→"); if (!z.leer) fehlt.push("space"); }
  if (BACK && prev && !z.links) fehlt.push("←");
  if (fehlt.length) hinweise.push(`${label(i)}: trigger missing – ${fehlt.join(", ")}`);
  // Child links: info only
  if ("findAll" in s) for (const k of s.findAll(x => x.reactions && x.reactions.length)) for (const x of nav(k)) if (x.to) {
    const j = idx.get(x.to);
    links.push({ folie: label(i), knoten: k.name, ziel: j === undefined ? x.to : label(j) });
  }
});
const starts = (page.flowStartingPoints || []).map(f => f.nodeId);
if (slides.length && !starts.includes(slides[0].id)) problems.push(`First slide "${slides[0].name}" is not a flow starting point`);
slides.forEach((s, i) => { if (i > 0 && !incoming.has(s.id)) problems.push(`${label(i)} is unreachable when navigating forward (skipped)`); });
if (numbered) { const ns = slides.map(num); ns.forEach((n, i) => { if (i && n !== ns[i - 1] + 1) problems.push(`Numbering: ${ns[i - 1]} → ${n}`); }); }
else hinweise.push("Slides not numbered throughout – order assumed by position");

return { ok: problems.length === 0, page: page.name, folien: slides.length, flowStarts: starts.length, problems, hinweise, navProFolie, links: { n: links.length, ex: links.slice(0, MAX_LINKS) } };
