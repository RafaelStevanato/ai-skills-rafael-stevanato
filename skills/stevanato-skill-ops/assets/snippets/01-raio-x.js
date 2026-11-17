const html = document.documentElement.outerHTML, txt = document.body?.innerText ?? "";
const vis = e => e.checkVisibility?.({ checkOpacity: true, checkVisibilityCSS: true }) && e.getBoundingClientRect().height > 30;
const algumVisivel = sel => [...document.querySelectorAll(sel)].some(vis);
const bloqueio = Object.entries({
  "cloudflare/turnstile": algumVisivel('.cf-turnstile, iframe[src*="challenges.cloudflare.com"]') || /just a moment|verifying you are human|verifique se você é humano/i.test(txt),
  "recaptcha-visivel": algumVisivel('iframe[src*="recaptcha"][title*="challenge"], iframe[src*="recaptcha/api2/bframe"], .g-recaptcha'),
  "hcaptcha-visivel": algumVisivel('iframe[src*="hcaptcha.com"]'),
  "datadome": /captcha-delivery\.com/i.test(html),
  "perimeterx": /px-captcha/i.test(html),
  "imperva": /pardon our interruption|_Incapsula_Resource/i.test(html + txt),
  "akamai": /access denied[\s\S]*reference #/i.test(txt),
  "google-sorry": /\/sorry\/|unusual traffic|tráfego incomum/i.test(location.href + txt),
  "muro-de-login": /account-verification|para continuar, acesse|sign in to continue|faça login para continuar/i.test(location.href + txt),
  "texto-verificacao": /verificação adicional|não sou um robô|i'm not a robot|confirme que você é humano/i.test(txt),
}).filter(([, v]) => v).map(([k]) => k);
const protecaoNoEnvio = (html.match(/recaptcha\/(api|enterprise)\.js|hcaptcha\.com\/1\/api|challenges\.cloudflare\.com\/turnstile/gi) ?? []).length > 0;
const botoes = [...document.querySelectorAll("button,a,[role=button]")].filter(vis);
({
  url: location.href, titulo: document.title, frameK: "x_frame = x_css * (largura do frame do screenshot / " + innerWidth + ")",
  bloqueio, protecaoNoEnvio,
  cookies: botoes.map(b => b.innerText.trim()).filter(t => /cookie|aceit|rejeit|recus|não aceito|necess|configur|prosseguir|concordo/i.test(t)).slice(0, 8),
  modais: [...document.querySelectorAll('[role=dialog],[aria-modal=true],.modal,[class*=Modal],[class*=overlay]')].filter(vis).map(m => m.innerText.slice(0, 80)).slice(0, 3),
  iframes: [...document.querySelectorAll("iframe,frame")].filter(vis).map(f => { try { return f.contentDocument ? "mesma-origem " + f.src.slice(0, 60) : "outra-origem " + f.src.slice(0, 60); } catch { return "outra-origem " + f.src.slice(0, 60); } }),
  shadowHosts: [...document.querySelectorAll("*")].filter(e => e.shadowRoot).map(e => e.tagName.toLowerCase()).slice(0, 5),
  formularios: [...document.forms].map(f => f.querySelectorAll("input:not([type=hidden]),select,textarea").length),
  apis: performance.getEntriesByType("resource").map(r => r.name).filter(n => /\/api\/|graphql|\.json(\?|$)/i.test(n) && !/google|gtm|doubleclick|facebook|hotjar|clarity|analytics|sentry|unleash/i.test(n)).slice(-8),
})
