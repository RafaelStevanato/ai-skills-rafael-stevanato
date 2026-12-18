const ler = (doc, via = "doc") => [...doc.querySelectorAll("frame,iframe")].flatMap(f => {
  const nome = `${via}>${f.tagName.toLowerCase()}${f.name ? "[" + f.name + "]" : ""}`;
  try {
    const d = f.contentDocument;
    return [{ via: nome, texto: (d.body?.innerText ?? "").trim().slice(0, 300) }, ...ler(d, nome)];
  } catch {
    return [{ via: nome, texto: null, src: f.src.slice(0, 60) }];
  }
});
ler(document)
