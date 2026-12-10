// design-ops · figma-wireframe-kit.js – creates the low-fi kit (WRITES) – run via use_figma (phase 3b, dops-wireframe).
// Goal: wireframes with the same structure as hi-fi – variables with ROLE names (grey values), text styles, components
// named like the later library. Phase 4/6 overwrites the values from DESIGN.md; screens and instances stay.
// Idempotent: existing variables, styles and components (same name) stay unchanged, only missing ones are created.
// Identifiers are canonical English (knowledge/identifiers.md): page "Wireframe Kit", variant property "State",
// text styles Title · Heading · Body · Small · Label. Kits created before 1.0.0 with German names (page "Wireframe-Kit",
// styles "Titel" …, components "Atoms/Eingabefeld" with "Zustand=…") are detected via ALIASES and reused, not duplicated.
// Canvas placeholder text is human-facing: set LANG to docs_language; unknown languages fall back to English.
// If a design system exists (STATUS.md → design_system), use its library in the neutral theme instead.

const LANG = "en"; // set to docs_language from dops-config.py (e.g. "de")
const STRINGS = {
  en: { action: "Action", fieldLabel: "Label", placeholder: "Placeholder", value: "Value", hint: "How to fix this", option: "Option",
        image: "Image", title: "Title", meta: "Metadata", status: "Status", cardTitle: "Card title", cardBody: "Short content in one or two lines.",
        note: "Behaviour, rule or open question", content: "Content", product: "Product name", area: "Area" },
  de: { action: "Aktion", fieldLabel: "Bezeichnung", placeholder: "Platzhalter", value: "Wert", hint: "Hinweis zur Korrektur", option: "Option",
        image: "Bild", title: "Titel", meta: "Metadaten", status: "Status", cardTitle: "Kartentitel", cardBody: "Kurzer Inhalt in ein, zwei Zeilen.",
        note: "Verhalten, Regel oder offene Frage", content: "Inhalt", product: "Produktname", area: "Bereich" },
};
const T = k => (STRINGS[LANG] || STRINGS.en)[k] || STRINGS.en[k];

const PAGE_NAMES = ["Wireframe Kit", "Wireframe-Kit"];   // canonical first, then German alias
const FONT = "Inter";
const COLORS = {           // role → grey value (0–1); role names must reappear in DESIGN.md
  "bg": 1, "surface": 0.98, "surface-muted": 0.94, "border": 0.82, "text": 0.13, "text-muted": 0.45,
  "primary": 0.25, "on-primary": 1, "focus": 0.35, "danger": 0.3, "note": null,  // note = annotation yellow
};
const SPACING = { "xs": 4, "sm": 8, "md": 12, "lg": 16, "xl": 24, "2xl": 32 };
const RADIUS = { "sm": 4, "md": 8 };
const TEXT = { "Title": [28, "Semi Bold"], "Heading": [20, "Semi Bold"], "Body": [14, "Regular"], "Small": [12, "Regular"], "Label": [13, "Medium"] };
// German names from kits created before 1.0.0 – reused if present (text styles and component/set names)
const ALIASES = {
  "Title": ["Titel"], "Heading": ["Überschrift"], "Body": ["Text"], "Small": ["Klein"],
  "Atoms/Input": ["Atoms/Eingabefeld"], "Atoms/Select": ["Atoms/Auswahl"], "Atoms/Image": ["Atoms/Bild"],
  "Molecules/List Row": ["Molecules/Listenzeile"], "Molecules/Card": ["Molecules/Karte"], "Annotation/Note": ["Annotation/Notiz"],
  "Templates/Content (Placeholder)": ["Templates/Inhalt (Platzhalter)"],
  "Templates/App Shell Desktop": ["Templates/App-Shell Desktop"], "Templates/App Shell Mobile": ["Templates/App-Shell Mobil"],
};
const names = k => [k, ...(ALIASES[k] || [])];
const reused = [];   // German aliases found and reused

for (const s of ["Regular", "Medium", "Semi Bold"]) await figma.loadFontAsync({ family: FONT, style: s });
let page = figma.root.children.find(p => p.name === PAGE_NAMES[0]) || figma.root.children.find(p => PAGE_NAMES.includes(p.name));
if (!page) { page = figma.createPage(); page.name = PAGE_NAMES[0]; }
else if (page.name !== PAGE_NAMES[0]) reused.push("page " + page.name);
await figma.setCurrentPageAsync(page);
const made = { variables: [], styles: [], components: [] };

// --- Variables ----------------------------------------------------------------
const collections = await figma.variables.getLocalVariableCollectionsAsync();
const locals = await figma.variables.getLocalVariablesAsync();
function coll(name) {
  let c = collections.find(x => x.name === name);
  if (!c) { c = figma.variables.createVariableCollection(name); collections.push(c); }
  return c;
}
function variable(cname, name, type, value, scopes) {
  const c = coll(cname);
  let v = locals.find(x => x.name === name && x.variableCollectionId === c.id);
  if (!v) { v = figma.variables.createVariable(name, c, type); v.setValueForMode(c.modes[0].modeId, value); if (scopes) v.scopes = scopes; locals.push(v); made.variables.push(cname + "/" + name); }
  return v;
}
const V = {};
for (const [k, g] of Object.entries(COLORS)) V["color/" + k] = variable("Color", k, "COLOR", g === null ? { r: 1, g: 0.93, b: 0.6, a: 1 } : { r: g, g: g, b: g, a: 1 });
for (const [k, n] of Object.entries(SPACING)) V["spacing/" + k] = variable("Spacing", k, "FLOAT", n, ["GAP", "WIDTH_HEIGHT"]);
for (const [k, n] of Object.entries(RADIUS)) V["radius/" + k] = variable("Radius", k, "FLOAT", n, ["CORNER_RADIUS"]);

// --- Text styles ---------------------------------------------------------------
const styles = await figma.getLocalTextStylesAsync();
const S = {};
for (const [k, [size, w]] of Object.entries(TEXT)) {
  let st = styles.find(x => x.name === k) || styles.find(x => names(k).includes(x.name));
  if (st && st.name !== k) reused.push("style " + st.name);
  if (!st) { st = figma.createTextStyle(); st.name = k; st.fontName = { family: FONT, style: w }; st.fontSize = size; st.lineHeight = { unit: "PERCENT", value: 140 }; made.styles.push(k); }
  S[k] = st;
}

// --- Helpers ------------------------------------------------------------------
const fill = (n, role) => { n.fills = [figma.variables.setBoundVariableForPaint({ type: "SOLID", color: { r: 0, g: 0, b: 0 } }, "color", V["color/" + role])]; };
const stroke = (n, role) => { n.strokes = [figma.variables.setBoundVariableForPaint({ type: "SOLID", color: { r: 0, g: 0, b: 0 } }, "color", V["color/" + role])]; n.strokeWeight = 1; };
const radius = (n, k) => { for (const f of ["topLeftRadius", "topRightRadius", "bottomLeftRadius", "bottomRightRadius"]) n.setBoundVariable(f, V["radius/" + k]); };
function auto(n, dir, gap, pad) {
  n.layoutMode = dir; n.primaryAxisSizingMode = "AUTO"; n.counterAxisSizingMode = "AUTO";
  if (gap) n.setBoundVariable("itemSpacing", V["spacing/" + gap]);
  if (pad) { const [py, px] = pad; for (const f of ["paddingTop", "paddingBottom"]) n.setBoundVariable(f, V["spacing/" + py]); for (const f of ["paddingLeft", "paddingRight"]) n.setBoundVariable(f, V["spacing/" + px]); }
  return n;
}
async function text(chars, style, role) {
  const t = figma.createText(); await t.setTextStyleIdAsync(S[style].id); t.characters = chars; fill(t, role || "text"); return t;
}
const existing = new Set(page.findAll(n => n.type === "COMPONENT" || n.type === "COMPONENT_SET").map(n => n.name));
const sections = {};
function section(name) {
  if (!sections[name]) { sections[name] = page.children.find(c => c.type === "SECTION" && c.name === name) || (() => { const s = figma.createSection(); s.name = name; page.appendChild(s); return s; })(); }
  return sections[name];
}
// create a component or set only if neither the name nor a German alias exists. build() returns a component; variants: [[name, build], …]
async function component(sec, name, build, variants) {
  const found = names(name).find(n => existing.has(n));
  if (found) { if (found !== name) reused.push("component " + found); return null; }
  let node;
  if (variants) {
    const comps = [];
    for (const [vn, b] of variants) { const c = await b(); c.name = vn; comps.push(c); }
    node = figma.combineAsVariants(comps, section(sec)); auto(node, "HORIZONTAL", "xl", ["xl", "xl"]); node.layoutWrap = "WRAP";
  } else { node = await build(); section(sec).appendChild(node); }
  node.name = name; made.components.push(name); return node;
}
// add a text property to a (set) node and connect it to the text nodes
function textProp(node, prop, def, finder) {
  const key = node.addComponentProperty(prop, "TEXT", def);
  const targets = node.type === "COMPONENT_SET" ? node.children.map(finder) : [finder(node)];
  for (const t of targets) if (t) t.componentPropertyReferences = { characters: key };
}
const byName = n => c => c.findOne(x => x.type === "TEXT" && x.name === n);

// --- Atoms -------------------------------------------------------------------
async function button(kind) {
  const c = auto(figma.createComponent(), "HORIZONTAL", "sm", ["sm", "lg"]); c.primaryAxisAlignItems = "CENTER"; c.counterAxisAlignItems = "CENTER"; radius(c, "sm");
  if (kind === "Primary") fill(c, "primary"); else { fill(c, "bg"); stroke(c, "border"); }
  const t = await text(T("action"), "Label", kind === "Primary" ? "on-primary" : "text"); t.name = "Label"; c.appendChild(t); return c;
}
const b = await component("Atoms", "Atoms/Button", null, [["Type=Primary", () => button("Primary")], ["Type=Secondary", () => button("Secondary")]]);
if (b) textProp(b, "Label", T("action"), byName("Label"));

async function field(state, select) {
  const c = auto(figma.createComponent(), "VERTICAL", "xs"); c.counterAxisSizingMode = "FIXED"; c.resize(280, c.height);
  const l = await text(T("fieldLabel"), "Label"); l.name = "Label"; c.appendChild(l);
  const box = auto(figma.createFrame(), "HORIZONTAL", "sm", ["sm", "md"]); box.name = "Field"; fill(box, "bg"); stroke(box, state === "Error" ? "danger" : "border"); radius(box, "sm");
  box.layoutAlign = "STRETCH"; box.counterAxisAlignItems = "CENTER";
  const v = await text(state === "Empty" ? T("placeholder") : T("value"), "Body", state === "Empty" ? "text-muted" : "text"); v.name = "Value"; v.layoutGrow = 1; box.appendChild(v);
  if (select) { const a = await text("▾", "Body", "text-muted"); a.name = "Arrow"; box.appendChild(a); }
  c.appendChild(box);
  if (state === "Error") { const h = await text(T("hint"), "Small", "danger"); h.name = "Hint"; c.appendChild(h); }
  return c;
}
for (const [nm, sel] of [["Atoms/Input", false], ["Atoms/Select", true]]) {
  const f = await component("Atoms", nm, null, ["Empty", "Filled", "Error"].map(s => ["State=" + s, () => field(s, sel)]));
  if (f) { textProp(f, "Label", T("fieldLabel"), byName("Label")); textProp(f, "Value", T("value"), byName("Value")); }
}

async function check(on) {
  const c = auto(figma.createComponent(), "HORIZONTAL", "sm"); c.counterAxisAlignItems = "CENTER";
  const box = figma.createFrame(); box.name = "Box"; box.resize(16, 16); radius(box, "sm"); fill(box, on ? "primary" : "bg"); stroke(box, on ? "primary" : "border"); c.appendChild(box);
  const t = await text(T("option"), "Body"); t.name = "Label"; c.appendChild(t); return c;
}
const ck = await component("Atoms", "Atoms/Checkbox", null, [["Checked=No", () => check(false)], ["Checked=Yes", () => check(true)]]);
if (ck) textProp(ck, "Label", T("option"), byName("Label"));

await component("Atoms", "Atoms/Image", async () => {
  const c = auto(figma.createComponent(), "VERTICAL"); c.primaryAxisSizingMode = "FIXED"; c.counterAxisSizingMode = "FIXED"; c.resize(240, 160);
  c.primaryAxisAlignItems = "CENTER"; c.counterAxisAlignItems = "CENTER"; fill(c, "surface-muted"); stroke(c, "border"); radius(c, "sm");
  c.appendChild(await text(T("image"), "Small", "text-muted")); return c;
});
await component("Atoms", "Atoms/Icon", async () => { const c = figma.createComponent(); c.resize(20, 20); radius(c, "sm"); fill(c, "border"); return c; });
const tx = await component("Atoms", "Atoms/Text", null, Object.keys(TEXT).map(k => ["Role=" + k, async () => { const c = auto(figma.createComponent(), "HORIZONTAL"); const t = await text(k, k); t.name = "Text"; c.appendChild(t); return c; }]));
if (tx) textProp(tx, "Text", "Text", byName("Text"));

// --- Molecules ---------------------------------------------------------------
await component("Molecules", "Molecules/List Row", async () => {
  const c = auto(figma.createComponent(), "HORIZONTAL", "md", ["md", "lg"]); c.counterAxisAlignItems = "CENTER"; c.primaryAxisSizingMode = "FIXED"; c.resize(560, c.height); fill(c, "bg"); stroke(c, "border"); c.strokeTopWeight = c.strokeLeftWeight = c.strokeRightWeight = 0;
  const col = auto(figma.createFrame(), "VERTICAL", "xs"); col.fills = []; col.layoutGrow = 1;
  const t1 = await text(T("title"), "Label"); t1.name = "Title"; const t2 = await text(T("meta"), "Small", "text-muted"); t2.name = "Meta"; col.appendChild(t1); col.appendChild(t2); c.appendChild(col);
  const s = await text(T("status"), "Small", "text-muted"); s.name = "Status"; c.appendChild(s);
  textProp(c, "Title", T("title"), byName("Title")); textProp(c, "Meta", T("meta"), byName("Meta")); textProp(c, "Status", T("status"), byName("Status")); return c;
});
await component("Molecules", "Molecules/Card", async () => {
  const c = auto(figma.createComponent(), "VERTICAL", "sm", ["lg", "lg"]); c.counterAxisSizingMode = "FIXED"; c.resize(280, c.height); fill(c, "surface"); stroke(c, "border"); radius(c, "md");
  const t1 = await text(T("cardTitle"), "Label"); t1.name = "Title"; const t2 = await text(T("cardBody"), "Body", "text-muted"); t2.name = "Content"; t2.layoutAlign = "STRETCH"; t2.textAutoResize = "HEIGHT";
  c.appendChild(t1); c.appendChild(t2); textProp(c, "Title", T("cardTitle"), byName("Title")); textProp(c, "Content", T("cardBody"), byName("Content")); return c;
});
await component("Annotation", "Annotation/Note", async () => {
  const c = auto(figma.createComponent(), "VERTICAL", "xs", ["sm", "md"]); c.counterAxisSizingMode = "FIXED"; c.resize(240, c.height); fill(c, "note"); radius(c, "sm");
  const t = await text(T("note"), "Small"); t.name = "Note"; t.layoutAlign = "STRETCH"; t.textAutoResize = "HEIGHT"; c.appendChild(t);
  textProp(c, "Note", T("note"), byName("Note")); return c;
});

// --- Templates (app shell with content slot as instance swap) ----------------
const slot = await component("Templates", "Templates/Content (Placeholder)", async () => {
  const c = auto(figma.createComponent(), "VERTICAL", null, ["xl", "xl"]); c.primaryAxisSizingMode = "FIXED"; c.counterAxisSizingMode = "FIXED"; c.resize(400, 240); c.primaryAxisAlignItems = "CENTER"; c.counterAxisAlignItems = "CENTER"; fill(c, "surface-muted");
  c.appendChild(await text(T("content"), "Body", "text-muted")); return c;
}) || page.findOne(n => n.type === "COMPONENT" && names("Templates/Content (Placeholder)").includes(n.name));
async function shell(w, h, mobile) {
  const c = auto(figma.createComponent(), "VERTICAL"); c.primaryAxisSizingMode = "FIXED"; c.counterAxisSizingMode = "FIXED"; c.resize(w, h); fill(c, "bg"); c.clipsContent = true;
  const head = auto(figma.createFrame(), "HORIZONTAL", "md", ["md", "xl"]); head.name = "Header"; head.layoutAlign = "STRETCH"; head.counterAxisAlignItems = "CENTER"; fill(head, "surface"); stroke(head, "border"); head.strokeTopWeight = head.strokeLeftWeight = head.strokeRightWeight = 0;
  const ht = await text(T("product"), "Label"); ht.name = "Product"; head.appendChild(ht); c.appendChild(head);
  const body = auto(figma.createFrame(), "HORIZONTAL"); body.name = "Body"; body.layoutAlign = "STRETCH"; body.layoutGrow = 1; body.fills = [];
  if (!mobile) { const nav = auto(figma.createFrame(), "VERTICAL", "sm", ["xl", "lg"]); nav.name = "Navigation"; nav.counterAxisSizingMode = "FIXED"; nav.resize(220, nav.height); nav.layoutAlign = "STRETCH"; fill(nav, "surface"); for (const i of [1, 2, 3]) nav.appendChild(await text(T("area") + " " + i, "Body")); body.appendChild(nav); }
  const inst = slot.createInstance(); inst.name = "Content"; inst.layoutGrow = 1; inst.layoutAlign = "STRETCH"; body.appendChild(inst); c.appendChild(body);
  const key = c.addComponentProperty("Content", "INSTANCE_SWAP", slot.id); inst.componentPropertyReferences = { mainComponent: key };
  textProp(c, "Product", T("product"), byName("Product")); return c;
}
await component("Templates", "Templates/App Shell Desktop", () => shell(1440, 900, false));
await component("Templates", "Templates/App Shell Mobile", () => shell(390, 844, true));

// --- Arrange sections (sections have no Auto Layout: stack content, wrap the section around it) --------
let y = 0;
if (made.components.length) for (const name of ["Atoms", "Molecules", "Annotation", "Templates"]) {
  const s = sections[name] || page.children.find(c => c.type === "SECTION" && c.name === name); if (!s) continue;
  let x = 80, h = 0;
  for (const k of s.children) { k.x = x; k.y = 80; x += k.width + 48; h = Math.max(h, k.height); }
  s.resizeWithoutConstraints(Math.max(x + 32, 400), h + 160); s.x = 0; s.y = y; y += h + 240;
}
return { seite: page.name, neu: made, reusedAliases: reused, hinweis: made.components.length ? "Kit extended" : "Kit complete – nothing created" };
