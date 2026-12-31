"use strict";
const c = window.CURRICULUM;
const $ = id => document.getElementById(id);
const norm = s => String(s ?? "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
const REPO = "https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program/blob/main/";
function el(tag, text, cls) { const e = document.createElement(tag); if (text !== undefined) e.textContent = text; if (cls) e.className = cls; return e; }
function addOption(select, value, label) { const o = el("option", label); o.value = value; select.appendChild(o); }
function stat(n, label) { const d = el("div", undefined, "stat"); d.append(el("strong", String(n)), el("span", label)); return d; }
function card(title, lines) { const d = el("div", undefined, "card"); d.append(el("h3", title)); lines.forEach(t => d.append(el("p", t))); return d; }

document.title = c.title;
$("program").textContent = c.title;
$("scope").textContent = c.scope + " " + c.boundary;
$("stats").append(stat(c.totals.blocks, "bloques"), stat(c.totals.lessons, "clases previstas"),
  stat(c.totals.developed, "iniciales desarrolladas"), stat(c.totals.hours, "horas estimadas"), stat(c.version, "versión"));
c.roles.forEach((r, i) => addOption($("role"), String(i), r.name));
c.blocks.forEach(b => addOption($("block"), b.id, b.id + " · " + b.title));

function render() {
  const q = norm($("search").value.trim()), role = $("role").value, block = $("block").value;
  const allowed = role === "" ? null : new Set(c.roles[Number(role)].block_ids);
  const root = $("blocks"); root.replaceChildren(); let nb = 0, nl = 0;
  for (const b of c.blocks) {
    if ((block && block !== b.id) || (allowed && !allowed.has(b.id))) continue;
    const blockMatch = norm(b.id + " " + b.title + " " + b.standard).includes(q);
    const ls = b.lessons.filter(l => !q || blockMatch || norm(l.id + " " + l.title).includes(q));
    if (!ls.length) continue;
    nb++; nl += ls.length;
    const d = el("details"); if (q || block) d.open = true;
    const s = el("summary", b.id + " · " + b.title); s.append(el("span", b.standard, "tag"), el("span", ls.length + " clases", "tag"));
    d.append(s);
    const ul = el("ul");
    for (const l of ls) {
      const li = el("li");
      if (l.path) { const a = el("a", l.id + " — " + l.title); a.href = REPO + l.path; a.rel = "noopener"; li.append(a); }
      else li.append(document.createTextNode(l.id + " — " + l.title));
      li.append(el("span", l.status === "planificada" ? "planificada" : "desarrollada-inicial", "tag"));
      ul.append(li);
    }
    d.append(ul); root.append(d);
  }
  $("results").textContent = nb + " bloques · " + nl + " clases";
}
["search", "role", "block"].forEach(id => $(id).addEventListener("input", render));
render();

c.roles.forEach(r => $("roleCards").append(card(r.name, [r.nature + " — " + r.goal, "Bloques: " + r.block_ids.join(", ")])));
function renderTerms() {
  const q = norm($("termSearch").value); const root = $("terms"); root.replaceChildren();
  c.glossary.filter(t => !q || norm(t.term + " " + t.simple + " " + t.formal).includes(q))
    .forEach(t => root.append(card(t.term, ["Sencillo: " + t.simple, "Definición de trabajo: " + t.formal])));
}
$("termSearch").addEventListener("input", renderTerms); renderTerms();
c.sources.forEach(s => {
  const d = card(s.name, [s.scope]); const a = el("a", "Abrir ficha"); a.href = s.url; a.rel = "noopener"; d.append(a); $("sourceCards").append(d);
});
document.querySelectorAll(".tabs button").forEach(btn => btn.addEventListener("click", () => {
  document.querySelectorAll(".tabs button").forEach(b => b.setAttribute("aria-pressed", String(b === btn)));
  ["catalog", "roles", "glossary", "sources"].forEach(id => { $(id).hidden = id !== btn.dataset.tab; });
}));
