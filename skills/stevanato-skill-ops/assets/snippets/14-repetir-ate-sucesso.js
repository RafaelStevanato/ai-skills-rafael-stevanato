const m = document.querySelector("#flash")?.innerText ?? "";
if (/successful|sucesso/i.test(m)) throw new Error("SUCESSO: " + m.trim());
m.trim()
