const menuToggle = document.querySelector('#menuToggle');
const navLinks = document.querySelector('#navLinks');
menuToggle.addEventListener('click', () => {
  const open = navLinks.classList.toggle('open');
  menuToggle.setAttribute('aria-expanded', String(open));
});
navLinks.querySelectorAll('a').forEach(link => link.addEventListener('click', () => {
  navLinks.classList.remove('open');
  menuToggle.setAttribute('aria-expanded', 'false');
}));

async function loadProjects() {
  const grid = document.querySelector('#projectsGrid');
  try {
    const response = await fetch('/api/projects');
    if (!response.ok) throw new Error('Could not load projects');
    const projects = await response.json();
    document.querySelector('#projectCount').textContent = `${String(projects.length).padStart(2,'0')} PROJECTS`;
    grid.innerHTML = projects.map((project, index) => `
      <article class="project-card">
        <div class="project-visual">${String(index + 1).padStart(2,'0')} / ${escapeHtml(project.shortName)}</div>
        <div class="project-content">
          <span class="project-meta">${escapeHtml(project.category)}</span>
          <h3>${escapeHtml(project.title)}</h3>
          <p>${escapeHtml(project.description)}</p>
          <div class="tags">${project.technologies.map(tag => `<span>${escapeHtml(tag)}</span>`).join('')}</div>
        </div>
      </article>`).join('');
  } catch (error) {
    grid.innerHTML = '<p class="loading-card">Projects are temporarily unavailable. Please refresh the page.</p>';
    document.querySelector('#projectCount').textContent = 'API UNAVAILABLE';
    console.error(error);
  }
}
function escapeHtml(value) {
  return String(value).replace(/[&<>"']/g, char => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[char]));
}

document.querySelector('#contactForm').addEventListener('submit', async event => {
  event.preventDefault();
  const form = event.currentTarget;
  const status = document.querySelector('#formStatus');
  const submit = form.querySelector('button[type="submit"]');
  const payload = Object.fromEntries(new FormData(form).entries());
  submit.disabled = true;
  status.textContent = 'Sending your message...';
  try {
    const response = await fetch('/api/contact', {
      method: 'POST',
      headers: {'Content-Type':'application/json'},
      body: JSON.stringify(payload)
    });
    const result = await response.json();
    if (!response.ok) throw new Error(result.message || 'Unable to send message');
    status.textContent = 'Thanks! Your message has been saved successfully.';
    form.reset();
  } catch (error) {
    status.textContent = error.message || 'Something went wrong. Please try again.';
  } finally {
    submit.disabled = false;
  }
});
loadProjects();
