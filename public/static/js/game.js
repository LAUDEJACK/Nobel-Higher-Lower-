const urlParams = new URLSearchParams(window.location.search);
const lang = urlParams.get('lang') || localStorage.getItem('gameLang') || 'en';

let currentCandidateA = null;
let currentCandidateB = null;
let score = 0;

document.addEventListener('DOMContentLoaded', () => {
  setupUIStrings();
  initGame();
});

function setupUIStrings() {
  if (lang === 'pt') {
    document.getElementById('lbl-home').textContent = 'Início';
    document.getElementById('lbl-score').textContent = 'Pontuação';
    document.getElementById('lbl-compare-a').textContent = 'Candidato A';
    document.getElementById('lbl-compare-b').textContent = 'Candidato B';
    document.getElementById('lbl-prizes-a').textContent = 'Prêmios Principais';
    document.getElementById('lbl-prizes-b').textContent = 'Prêmios Principais';
    document.getElementById('prompt-choice').textContent = 'O Candidato B tem mais prêmios que o A?';
    document.getElementById('btn-higher').textContent = 'Maior';
    document.getElementById('btn-equal').textContent = 'Igual';
    document.getElementById('btn-lower').textContent = 'Menor';
    document.getElementById('btn-next').textContent = 'Próxima Rodada ▶';
    document.getElementById('modal-title').textContent = 'Fim de Jogo!';
    document.getElementById('btn-restart').textContent = 'Jogar Novamente';
    document.getElementById('btn-quit').textContent = 'Sair';
  }
}

async function initGame() {
  score = 0;
  updateScoreUI();
  document.getElementById('game-over-modal').classList.add('hidden');

  try {
    const res = await fetch(`/api/game/pair?lang=${lang}`);
    const data = await res.json();
    currentCandidateA = data.candidate_a;
    currentCandidateB = data.candidate_b;
    renderRound();
  } catch (err) {
    console.error('Error starting game:', err);
  }
}

function renderRound() {
  // Render Candidate A
  const avatarA = document.getElementById('avatar-a');
  avatarA.innerHTML = `
    <img src="static/images/${currentCandidateA.image_slug}" 
         alt="${currentCandidateA.name}" 
         class="w-full h-full object-cover rounded-full"
         onerror="this.style.display='none'; this.nextElementSibling.style.display='flex';" />
    <span class="hidden w-full h-full items-center justify-center">${currentCandidateA.name.charAt(0)}</span>
  `;

  document.getElementById('name-a').textContent = currentCandidateA.name;
  document.getElementById('bio-a').textContent = currentCandidateA.bio;
  document.getElementById('count-a').textContent = currentCandidateA.total_prizes;

  // Render Candidate B
  const avatarB = document.getElementById('avatar-b');
  avatarB.innerHTML = `
    <img src="static/images/${currentCandidateB.image_slug}" 
         alt="${currentCandidateB.name}" 
         class="w-full h-full object-cover rounded-full"
         onerror="this.style.display='none'; this.nextElementSibling.style.display='flex';" />
    <span class="hidden w-full h-full items-center justify-center">${currentCandidateB.name.charAt(0)}</span>
  `;

  document.getElementById('name-b').textContent = currentCandidateB.name;
  document.getElementById('bio-b').textContent = currentCandidateB.bio;

  // Reset UI State
  document.getElementById('action-buttons').classList.remove('hidden');
  document.getElementById('result-box').classList.add('hidden');
}

async function makeChoice(choice) {
  try {
    const res = await fetch('/api/game/check', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        scientist_a_id: currentCandidateA.id,
        scientist_b_id: currentCandidateB.id,
        choice: choice,
        lang: lang
      })
    });

    const result = await res.json();

    // Reveal Candidate B score
    document.getElementById('count-b').textContent = currentCandidateB.total_prizes;
    document.getElementById('action-buttons').classList.add('hidden');
    document.getElementById('result-box').classList.remove('hidden');

    if (result.is_correct) {
      score++;
      updateScoreUI();
    } else {
      setTimeout(() => showGameOver(result), 1200);
    }
  } catch (err) {
    console.error('Error checking answer:', err);
  }
}

async function nextRound() {
  currentCandidateA = currentCandidateB;
  try {
    const res = await fetch(`/api/game/challenger?current_id=${currentCandidateA.id}&lang=${lang}`);
    currentCandidateB = await res.json();
    renderRound();
  } catch (err) {
    console.error('Error getting next challenger:', err);
  }
}

function updateScoreUI() {
  document.getElementById('score-val').textContent = score;
}

function showGameOver(result) {
  document.getElementById('modal-score').textContent = score;
  const detailsBox = document.getElementById('modal-details');

  const scA = result.scientist_a;
  const scB = result.scientist_b;

  detailsBox.innerHTML = `
    <p class="font-bold text-amber-400 border-b border-slate-700 pb-1">${scA.name}: ${scA.total_prizes} ${lang === 'pt' ? 'prêmio(s)' : 'award(s)'}</p>
    <p class="font-bold text-amber-400 border-b border-slate-700 pb-1 mt-2">${scB.name}: ${scB.total_prizes} ${lang === 'pt' ? 'prêmio(s)' : 'award(s)'}</p>
  `;

  document.getElementById('game-over-modal').classList.remove('hidden');
}

function restartGame() {
  initGame();
}

function goHome() {
  window.location.href = `index.html`;
}