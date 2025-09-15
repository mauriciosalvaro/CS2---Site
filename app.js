async function loadNews(){
  const res = await fetch('data/news.json?cache=' + Date.now());
  const {updated_at, items} = await res.json();
  document.getElementById('updated').textContent = new Date(updated_at).toLocaleString('pt-BR');

  const container = document.getElementById('news');
  const q = document.getElementById('search');
  function render(list){
    container.innerHTML = '';
    for (const n of list){
      const card = document.createElement('article');
      card.className = 'card';
      card.innerHTML = `
        <span class="badge">${n.source}</span>
        <h3><a href="${n.link}" target="_blank" rel="noopener noreferrer">${n.title}</a></h3>
        <p>${n.summary ?? ''}</p>
        <small>${new Date(n.published).toLocaleString('pt-BR')}</small>
      `;
      container.appendChild(card);
    }
  }
  render(items);

  q.addEventListener('input', () => {
    const term = q.value.toLowerCase().trim();
    render(items.filter(n => (n.title+n.summary).toLowerCase().includes(term)));
  });
}
loadNews();
