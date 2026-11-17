const ate = (cond, ms = 20000, passo = 250) => new Promise(ok => { const t0 = Date.now(); const i = setInterval(() => { const v = cond(); if (v || Date.now() - t0 > ms) { clearInterval(i); ok(v || null); } }, passo); });
await ate(() => document.querySelector(".bg-success")?.innerText)
