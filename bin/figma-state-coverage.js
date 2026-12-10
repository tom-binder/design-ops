// design-ops · figma-state-coverage.js – READ-ONLY comparison of expected states ↔ variants in Figma (rubric state-coverage Z1–Z14)
// Run via use_figma. Changes nothing. Origin: FB-006.1 (RETRO-001: 14 % missing states).
// Fill EXPECTED from `python3 "$DOPS_HOME/bin/state-matrix.py" docs/stories`.
// Looks for component sets "Pages/SC-xx …" on PAGE_NAME; actual states = values of the first variant property found in PROPS
// (canonical "State", German alias "Zustand"; if none exists: all variant values). The output field `prop` names the property used.
// Matching is normalised (lower case, no accents/punctuation); also a match if one name contains the other.
// Output per screen: missing (expected without variant), extra (variant without expectation), screens without a set.

const PAGE_NAME = "Screens";
const PROPS = ["State", "Zustand"];      // canonical first, then accepted aliases
const EXPECTED = {
  // "SC-02": ["Start", "No results", "Filled"],
};

const norm = s => s.toLowerCase().normalize("NFKD").replace(/[̀-ͯ]/g, "").replace(/ß/g, "ss").replace(/[^a-z0-9]+/g, " ").trim();
const SAME = [["default", "standard"]];   // German alias for the implicit single state (FB-013)
const canon = v => { for (const g of SAME) if (g.includes(v)) return g[0]; return v; };
const match = (a, b) => { const x = canon(norm(a)), y = canon(norm(b)); return x === y || (x.length > 3 && y.includes(x)) || (y.length > 3 && x.includes(y)); };

const page = figma.root.children.find(p => p.name === PAGE_NAME);
if (!page) return { error: "Page missing: " + PAGE_NAME };
await page.loadAsync();
const sets = page.findAll(n => (n.type === "COMPONENT_SET" || n.type === "COMPONENT") && /^Pages\/SC-\d+/.test(n.name) && n.parent.type !== "COMPONENT_SET");
const actual = {};
const propsFound = new Set();
for (const s of sets) {
  const id = s.name.match(/SC-\d+[a-z]?/)[0];
  const vals = new Set();
  if (s.type === "COMPONENT_SET") {
    const defs = s.componentPropertyDefinitions || {};
    const key = PROPS.find(p => p in defs && defs[p].type === "VARIANT");
    if (key) propsFound.add(key);
    for (const [k, d] of Object.entries(defs)) if (d.type === "VARIANT" && (!key || k === key)) d.variantOptions.forEach(v => vals.add(v));
  } else vals.add(s.name.replace(/^Pages\/SC-\d+[a-z]?\s*/, "") || "Default");
  actual[id] = { name: s.name, values: [...(actual[id]?.values || []), ...vals] };
}

const screens = [];
let soll = 0, fehlt = 0;
for (const [id, states] of Object.entries(EXPECTED)) {
  const a = actual[id];
  soll += states.length;
  if (!a) { fehlt += states.length; screens.push({ screen: id, set: null, missing: states }); continue; }
  const missing = states.filter(s => !a.values.some(v => match(s, v)));
  const extra = a.values.filter(v => !states.some(s => match(s, v)));
  fehlt += missing.length;
  screens.push({ screen: id, set: a.name, soll: states.length, ist: a.values.length, missing, extra });
}
const ohneSoll = Object.keys(actual).filter(id => !(id in EXPECTED));
return {
  prop: propsFound.size ? [...propsFound].join(" + ") : "– (no " + PROPS.join("/") + " property, all variant values used)",
  abdeckung: soll ? Math.round((soll - fehlt) / soll * 100) + " %" : "– (EXPECTED empty)",
  soll, fehlt, ohneSoll,
  screens: screens.filter(s => !s.set || s.missing.length || s.extra.length),
  vollstaendig: screens.filter(s => s.set && !s.missing.length && !s.extra.length).map(s => s.screen),
};
