const achados = new Set();
for (const s of [...document.scripts].map(s => s.src).filter(Boolean)) {
  try { const t = await (await fetch(s)).text(); for (const m of t.matchAll(/["'`](\/(?:api|v\d|graphql|apply|search)[^"'`\s]{0,80})["'`]/gi)) achados.add(m[1]); } catch {}
}
[...achados].slice(0, 40)
