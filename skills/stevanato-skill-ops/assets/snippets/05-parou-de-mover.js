const el = document.querySelector(".modal"); const pos = () => JSON.stringify(el.getBoundingClientRect());
let a = pos(); for (let i = 0; i < 20; i++) { await new Promise(r => setTimeout(r, 150)); const b = pos(); if (a === b) break; a = b; } a
