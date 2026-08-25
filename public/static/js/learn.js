const urlParams = new URLSearchParams(window.location.search);
const lang = urlParams.get('lang') || localStorage.getItem('gameLang') || 'en';

document.addEventListener('DOMContentLoaded', () => {
  setupUIStrings();
  fetchLaureates();
});

function setupUIStrings() {
  const title = document.getElementById('title-learn');
  const subtitle = document.getElementById('subtitle-learn');
  const lblHome = document.getElementById('lbl-home');

  if (lang === 'pt') {
    title.textContent = 'Galeria dos Cientistas';
    subtitle.textContent = 'Descubra os cientistas e suas contribuições';
    lblHome.textContent = 'Início';
  }
}

async function fetchLaureates() {
  try {
    const response = await fetch(`/api/laureates?lang=${lang}`);
    const data = await response.json();
    renderGallery(data);
  } catch (error) {
    console.error('Error fetching laureates:', error);
  }
}

function renderGallery(laureates) {
  const grid = document.getElementById('gallery-grid');
  grid.innerHTML = '';

  laureates.forEach(scientist => {
    const prizesHtml = scientist.prizes.length > 0
      ? scientist.prizes.map(p => `<li class="text-xs text-amber-300"><b>${p.year} (${p.category}):</b> ${p.rationale}</li>`).join('')
      : `<li class="text-xs text-slate-400 font-italic">${lang === 'pt' ? 'Nenhuma premiação listada' : 'No major prizes listed'}</li>`;

    const card = document.createElement('div');
    card.className = 'bg-slate-800 border border-slate-700 rounded-xl p-5 shadow-lg flex flex-col justify-between space-y-4';

    card.innerHTML = `
      <div>
        <div class="flex items-center space-x-4 mb-3">
          <div class="w-16 h-16 rounded-full bg-slate-700 flex items-center justify-center text-2xl font-bold text-amber-400 border border-slate-600 overflow-hidden shrink-0">
            <img src="static/images/${scientist.image_slug}" 
                 alt="${scientist.name}" 
                 class="w-full h-full object-cover"
                 onerror="this.style.display='none'; this.nextElementSibling.style.display='flex';" />
            <span class="hidden w-full h-full items-center justify-center">${scientist.name.charAt(0)}</span>
          </div>
          <div>
            <h3 class="text-lg font-bold text-white">${scientist.name}</h3>
            <span class="inline-block px-2.5 py-0.5 rounded-full text-xs font-semibold bg-amber-500/20 text-amber-300">
              ${scientist.total_prizes} ${lang === 'pt' ? 'Prêmio(s)' : 'Award(s)'}
            </span>
          </div>
        </div>
        <p class="text-slate-300 text-sm mb-4 leading-relaxed">${scientist.bio}</p>
      </div>
      <div class="border-t border-slate-700 pt-3">
        <h4 class="text-xs font-semibold text-slate-400 mb-2 uppercase tracking-wider">${lang === 'pt' ? 'Premiações:' : 'Awards:'}</h4>
        <ul class="space-y-1.5">${prizesHtml}</ul>
      </div>
    `;

    grid.appendChild(card);
  });
}

function goHome() {
  window.location.href = `index.html`;
}