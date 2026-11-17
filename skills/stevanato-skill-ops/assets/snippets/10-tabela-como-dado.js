const linhas = [...document.querySelectorAll("table tr, [role=row]")].map(r => [...r.querySelectorAll("th,td,[role=columnheader],[role=cell]")].map(c => c.innerText.trim()));
const [cab, ...dados] = linhas;
dados.map(l => Object.fromEntries(cab.map((h, i) => [h, l[i]])))  // e.g.: .find(o => o.Name === "Chrome")?.CPU
