// design-ops · figma-moodboard.js – creates a moodboard page in Figma (WRITES) – run via use_figma.
// Input: REFS (from docs/moodboard/refs.md or research). Image via a publicly reachable image URL (figma.createImageAsync).
// If an image does not load (CORS, login, not a direct image), a placeholder card with a hint is created – drag the screenshot in manually.
// Structure: page PAGE_NAME › section per group (style direction or topic) › Auto Layout cards (image, ID, title, why, source, origin).
// Idempotent: an existing card with the same ID is replaced.
// REFS fields: id, group, title, image, url, why, origin (German keys gruppe, titel, bild, warum, herkunft are accepted too).
// Canvas text is human-facing: set LANG to docs_language (dops-config.py show); unknown languages fall back to English.

const LANG = "en"; // set to docs_language from dops-config.py (e.g. "de")
const STRINGS = {
  en: { group: "References", origin: "AI suggestion", noImage: "⚠ Image not loaded – drag a screenshot here." },
  de: { group: "Referenzen", origin: "KI-Vorschlag", noImage: "⚠ Bild nicht geladen – Screenshot hier hineinziehen." },
};
const T = k => (STRINGS[LANG] || STRINGS.en)[k] || STRINGS.en[k];

const PAGE_NAME = "Moodboard";
const CARD_W = 360, IMG_H = 240, GAP = 24;
const REFS = [
  // { id: "M01", group: "Direction A – Calm precision", title: "…", image: "https://…/shot.png", url: "https://…", why: "…", origin: T("origin") },
];
// read a field by its English key, falling back to the German key (files/notes created before 1.0.0)
const F = (r, en, de) => r[en] !== undefined ? r[en] : r[de];
const ROW_NAMES = ["Cards", "Karten"];   // canonical first, then German alias (idempotent with older boards)

await figma.loadFontAsync({ family: "Inter", style: "Regular" });
await figma.loadFontAsync({ family: "Inter", style: "Semi Bold" });
let page = figma.root.children.find(p => p.name === PAGE_NAME);
if (!page) { page = figma.createPage(); page.name = PAGE_NAME; }
await page.loadAsync();

const text = (s, size, bold, w) => { const t = figma.createText(); t.fontName = { family: "Inter", style: bold ? "Semi Bold" : "Regular" }; t.fontSize = size; t.characters = s || ""; t.textAutoResize = "HEIGHT"; t.resize(w, t.height); return t; };
const groupOf = r => F(r, "group", "gruppe") || T("group");
const groups = [...new Set(REFS.map(groupOf))];
const result = [];
let y = 0;
for (const g of groups) {
  let sec = page.children.find(c => c.type === "SECTION" && c.name === g);
  if (!sec) { sec = figma.createSection(); sec.name = g; page.appendChild(sec); }
  let row = sec.children.find(c => ROW_NAMES.includes(c.name));
  if (!row) { row = figma.createFrame(); row.name = ROW_NAMES[0]; row.layoutMode = "HORIZONTAL"; row.layoutWrap = "WRAP"; row.itemSpacing = GAP; row.counterAxisSpacing = GAP; row.paddingTop = row.paddingBottom = row.paddingLeft = row.paddingRight = 48; row.primaryAxisSizingMode = "FIXED"; row.counterAxisSizingMode = "AUTO"; row.resize(4 * CARD_W + 3 * GAP + 96, 100); row.fills = []; sec.appendChild(row); }
  for (const r of REFS.filter(x => groupOf(x) === g)) {
    const old = row.children.find(c => c.name === r.id); if (old) old.remove();
    const card = figma.createFrame(); card.name = r.id; card.layoutMode = "VERTICAL"; card.itemSpacing = 8; card.paddingBottom = 16; card.counterAxisSizingMode = "FIXED"; card.primaryAxisSizingMode = "AUTO"; card.resize(CARD_W, 100); card.cornerRadius = 12; card.clipsContent = true;
    card.fills = [{ type: "SOLID", color: { r: 1, g: 1, b: 1 } }]; card.strokes = [{ type: "SOLID", color: { r: 0.88, g: 0.89, b: 0.9 } }];
    const img = figma.createRectangle(); img.name = "Image"; img.resize(CARD_W, IMG_H); img.fills = [{ type: "SOLID", color: { r: 0.94, g: 0.95, b: 0.96 } }];
    let ok = false;
    const src = F(r, "image", "bild");
    if (src) { try { const im = await figma.createImageAsync(src); img.fills = [{ type: "IMAGE", imageHash: im.hash, scaleMode: "FILL" }]; ok = true; } catch (e) {} }
    card.appendChild(img);
    const body = figma.createFrame(); body.name = "Text"; body.layoutMode = "VERTICAL"; body.itemSpacing = 6; body.paddingLeft = body.paddingRight = 16; body.fills = []; body.counterAxisSizingMode = "FIXED"; body.primaryAxisSizingMode = "AUTO"; body.resize(CARD_W, 10);
    body.appendChild(text(r.id + " · " + (F(r, "origin", "herkunft") || T("origin")), 11, true, CARD_W - 32));
    body.appendChild(text(F(r, "title", "titel"), 15, true, CARD_W - 32));
    body.appendChild(text(F(r, "why", "warum"), 13, false, CARD_W - 32));
    const link = text(r.url || "", 11, false, CARD_W - 32);
    if (r.url) link.hyperlink = { type: "URL", value: r.url };
    body.appendChild(link);
    if (!ok) body.appendChild(text(T("noImage"), 11, false, CARD_W - 32));
    card.appendChild(body);
    row.appendChild(card);
    result.push({ id: r.id, bild: ok });
  }
  sec.resizeWithoutConstraints(row.width, row.height); sec.y = y; sec.x = 0; y += row.height + 80;
}
return { seite: PAGE_NAME, karten: result.length, ohneBild: result.filter(x => !x.bild).map(x => x.id) };
