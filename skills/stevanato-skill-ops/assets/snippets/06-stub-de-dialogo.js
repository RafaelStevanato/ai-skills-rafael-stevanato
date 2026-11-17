window.__log = []; window.__resp = "RESPOSTA"; window.__aceitar = false;
for (const k of ["alert", "confirm", "prompt"]) { window[k] = (...a) => { window.__log.push({ k, msg: a[0] }); return k === "confirm" ? window.__aceitar : k === "prompt" ? window.__resp : undefined; }; }
window.open = (u) => { window.__log.push({ k: "open", url: new URL(String(u), location.href).href }); return null; };
"stubs prontos: ajuste window.__resp/__aceitar, clique e leia window.__log"
