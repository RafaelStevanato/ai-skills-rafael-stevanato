# egui (leia para criar a janela nativa)
| Decisão | Padrão do Speak e do Editor |
|---|---|
| Ambiente | Use Visual Studio Build Tools com C++ e Windows SDK. Confira o host MSVC com `rustc -vV` na raiz. Se o padrão local for GNU, aplique a cadeia de Base reproduzível só ao projeto. |
| Projeto | Inicie com `cargo new --bin --edition 2024` seguido do nome do app. Em pasta existente sem manifesto use `cargo init --bin --edition 2024`. Ajuste o pacote para `publish = false`. |
| Janela | Use `eframe::run_native`, `Renderer::Wgpu` e `ViewportBuilder`. Preserve moldura, arraste, encaixe e controles do Windows. Prefira barra escura e cantos do DWM quando disponíveis. Mantenha a janela funcional se o DWM recusar. |
| Escala | Use pontos lógicos. Ajuste a abertura à área útil do monitor descontando a moldura. Converta pixels físicos uma vez pelo DPI atual dividido por 96. Recalcule ao mover a janela. |
| Executável | Use `#![cfg_attr(not(debug_assertions), windows_subsystem = "windows")]` no binário gráfico. Incorpore o ícone no EXE por recurso `.ico` e use a mesma arte RGBA no viewport e na bandeja. Preserve o diagnóstico de erro de abertura. |

## Base reproduzível
Use o conjunto compatível dos projetos como ponto de partida. Preserve versões locais compatíveis. Ao atualizar, confira a árvore para evitar duplicar egui ou wgpu.
- Em `rust-toolchain.toml`, fixe uma cadeia disponível e compatível com o lock. Esta combinação foi verificada nos projetos.
```toml
[toolchain]
channel = "1.100.1-x86_64-pc-windows-msvc"
profile = "minimal"
components = ["rustfmt", "clippy"]
```
- Em `Cargo.toml`, mescle o bloco abaixo. Use `eframe::egui`. Remova Phosphor se já houver ícones e habilite só codecs usados.
```toml
[dependencies]
eframe = { version = "0.33.3", default-features = false, features = ["wgpu", "accesskit", "default_fonts"] }
wgpu = { version = "27", default-features = false, features = ["std", "dx12", "wgsl"] }
egui-phosphor = "0.11"
image = { version = "0.25", default-features = false, features = ["png"] }

[profile.release]
strip = true
```
- Gere `Cargo.lock` com `cargo generate-lockfile` se faltar. Após mudar dependências, rode `cargo check`, revise o diff e versione o lock do app.
- Prepare a compilação com `cargo fetch --locked --target x86_64-pc-windows-msvc`.
- Compile a entrega com `cargo build --release --locked`. Abra o EXE gerado em `target/release` fora da pasta do projeto.

## Compatibilidade gráfica
- Use DX12 com um adaptador que suporte a superfície. Aceite integrada e software compatível quando faltar GPU dedicada. Informe uma falha de inicialização sem depender da janela gráfica.
- Para renderização própria, compartilhe o dispositivo e a fila de `cc.wgpu_render_state`. Reutilize texturas. Recrie a superfície em `Lost` ou `Outdated`.
- Em perda do dispositivo, preserve o trabalho antes de tentar uma recuperação limitada. Diferencie perda simulada, execução em software e prova em GPU física.
- Se faltar suporte a um efeito, preserve a operação com a alternativa opaca de [Premium Glass](glass.md).
