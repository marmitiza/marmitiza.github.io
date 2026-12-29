// Trocar o prato de um dia ao tocar no azulejo. Sem JavaScript, os cinco pratos ficam fixos.
const calma = matchMedia('(prefers-reduced-motion: reduce)');
const anuncio = document.getElementById('anuncio');
for (const botao of document.querySelectorAll('.prato')) {
  const pratos = JSON.parse(botao.dataset.pratos), dia = botao.querySelector('b').textContent;
  const img = botao.querySelector('img'), nome = botao.querySelector('.nome');
  let i = 0, ocupado = false;
  const rotulo = () => botao.setAttribute('aria-label', `${dia}: ${pratos[i][1]}. Trocar prato`);
  rotulo();
  botao.addEventListener('click', async () => {
    if (ocupado) return;
    ocupado = true;
    const proximo = (i + 1) % pratos.length, src = `imagens/prato-${pratos[proximo][0]}.webp`;
    const nova = new Image(); nova.src = src;
    try { await nova.decode(); } catch { ocupado = false; return; } // sem rede, fica o prato atual
    const mudar = () => { i = proximo; img.src = src; nome.textContent = pratos[i][1]; rotulo(); anuncio.textContent = `${dia}: ${pratos[i][1]}`; };
    if (calma.matches) { mudar(); ocupado = false; return; }
    botao.classList.remove('troca'); void botao.offsetWidth; botao.classList.add('troca');
    setTimeout(mudar, 220);
    setTimeout(() => { ocupado = false; }, 450);
  });
}
