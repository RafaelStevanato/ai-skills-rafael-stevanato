const conta = () => document.querySelectorAll("SELETOR-DO-ITEM").length; let antes = -1, parado = 0;
for (let i = 0; i < 15 && parado < 2; i++) { window.scrollTo(0, document.body.scrollHeight); await new Promise(r => setTimeout(r, 1500)); const n = conta(); parado = n === antes ? parado + 1 : 0; antes = n; }
antes
