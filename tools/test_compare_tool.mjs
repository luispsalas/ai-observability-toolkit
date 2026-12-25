// Tests the logic of improving/index.html: node tools/test_compare_tool.mjs
import { readFileSync } from "node:fs";
const page = readFileSync(new URL("../improving/index.html", import.meta.url), "utf8");
const src = page.slice(page.indexOf("/* LOGIC START"), page.indexOf("/* LOGIC END */"));
const load = code => new Function(code + "; return { parseTable, makeRounds, tally, chance, winsNeeded, toCsv, SAMPLE };")();

function suite(L) {
  const bad = [], ok = (name, x) => { if (!x) bad.push(name); };
  const fails = t => { try { L.parseTable(t); return false; } catch { return true; } };
  // Reading a table
  const q = L.parseTable('A\tB\r\n"line 1\nline ""2"""\tx\n\n');
  ok("quoted cell", q.cases.length === 1 && q.cases[0][0] === 'line 1\nline "2"');
  ok("commas", L.parseTable('A,B\n"x, y",z').cases[0][0] === "x, y");
  ok("bad tables", ["", "A\tB", "A\nx", "A\tA\nx\ty", "A\tB\nx\t", "A\tB\nx\ty\tz", 'A\tB\n"x\ty'].every(fails));
  ok("limit", fails("A\tB\n" + "x\ty\n".repeat(301)) && !fails("A\tB\n" + "x\ty\n".repeat(300)));
  // Every pair of every case once, both sides used, repeats swapped and last
  let left = 0, total = 0;
  for (let run = 0; run < 300; run++) {
    const r = L.makeRounds(3, 5, Math.random), main = r.filter(x => !x.repeat), rep = r.filter(x => x.repeat);
    const id = x => [x.c, Math.min(x.first, x.second), Math.max(x.first, x.second)].join();
    ok("each pair once", main.length === 15 && new Set(main.map(id)).size === 15);
    ok("repeats", rep.length === 3 && r.slice(15).every(x => x.repeat) && rep.every(x => main.some(m => m.c === x.c && m.first === x.second && m.second === x.first)));
    left += main.filter(x => x.first < x.second).length; total += main.length;
  }
  ok("sides are balanced", Math.abs(left / total - 0.5) < 0.04);
  // Counting: a judge who always prefers version 1, whatever the side
  const r = L.makeRounds(2, 10, Math.random).map(x => ({ ...x, pick: x.first === 1 ? "first" : "second", reason: "big" }));
  const a = L.tally(2, r);
  ok("wins follow the version", a.t[1].won === 10 && a.t[0].lost === 10 && a.t[1].share === 1 && a.same === 2 && a.repeats === 2);
  ok("repeats do not count", a.why.big === 10);
  // A judge who always picks the first text shown contradicts every repeat
  const s = L.tally(2, L.makeRounds(2, 10, Math.random).map(x => ({ ...x, pick: "first" })));
  ok("side habit shows", s.same === 0 && s.repeats === 2);
  const t = L.tally(2, [{ c: 0, first: 0, second: 1, pick: "tie" }]);
  ok("no difference is half", t.t[0].share === 0.5 && t.t[1].tied === 1);
  // Probabilities against exact values
  const near = (x, y) => Math.abs(x - y) < 1e-9;
  ok("chance", near(L.chance(10, 11), 24 / 2048) && near(L.chance(1, 11), 24 / 2048) && near(L.chance(5, 6), 14 / 64) && L.chance(5, 10) === 1 && L.chance(0, 0) === 1);
  ok("wins needed", [[5, null], [6, 6], [8, 8], [10, 9], [12, 10], [20, 15], [30, 21], [50, 33]].every(([n, k]) => L.winsNeeded(n) === k));
  ok("csv", L.toCsv(['=a"', "b"], [{ c: 0, first: 0, second: 1, pick: "first" }]).includes('" =a"""'));
  ok("example loads", L.parseTable(L.SAMPLE.map(r => r.join("\t")).join("\n")).cases.length === 4);
  return [...new Set(bad)];
}
let failed = suite(load(src));
console.log(failed.length ? "FAILED: " + failed.join(", ") : "ok   the page's logic");
// Each fault must be caught
const faults = {
  "sides never shuffled": ["rng() < 0.5 ?", "true ?"],
  "repeats not swapped": ["first: r.second, second: r.first", "first: r.first, second: r.second"],
  "repeats counted": ["same++; continue; }", "same++; }"],
  "win given to the side": ["t[w].won++", "t[r.first].won++"],
  "one-sided chance": ["2 * below", "below"],
  "tie counts as a full win": ["v.tied / 2", "v.tied"],
  "empty text accepted": ["|| r.some(x => !x)", ""],
};
for (const [name, [from, to]] of Object.entries(faults)) {
  if (src.split(from).length !== 2) { failed.push(name); console.log("FAILED to plant: " + name); continue; }
  let caught; try { caught = suite(load(src.replace(from, to))).length > 0; } catch { caught = true; }
  console.log((caught ? "ok   caught: " : "MISSED: ") + name); if (!caught) failed.push(name);
}
console.log(failed.length ? "FAILED" : "ALL PASSED"); process.exit(failed.length ? 1 : 0);
