const inp = document.querySelector("input[type=file]");
const bytes = await (await fetch("URL-DO-ARQUIVO-ACESSIVEL-PELA-PAGINA")).blob(); // or new Blob(["conteúdo"])
const dt = new DataTransfer(); dt.items.add(new File([bytes], "curriculo.pdf", { type: "application/pdf" }));
inp.files = dt.files; inp.dispatchEvent(new Event("input", { bubbles: true })); inp.dispatchEvent(new Event("change", { bubbles: true }));
inp.files[0]?.name
