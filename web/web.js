(() => {
  const hd = document.querySelector('.hd');
  const onScroll = () => hd.classList.toggle('on', scrollY > 30);
  addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  const io = new IntersectionObserver((es) => es.forEach((e) => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { threshold: 0.12 });
  document.querySelectorAll('.rv').forEach((el) => io.observe(el));

  const form = document.getElementById('lead');
  // "Choose pack" buttons preselect the package in the form
  document.querySelectorAll('[data-pack]').forEach((b) => b.addEventListener('click', () => {
    if (form) form.pack.value = b.dataset.pack;
  }));
  if (form) form.addEventListener('submit', (e) => {
    e.preventDefault();
    const d = form.dataset;
    const body = [
      `${d.lname}: ${form.name.value}`,
      `${d.lbiz}: ${form.biz.value}`,
      `${d.lpack}: ${form.pack.value}`,
      '',
      form.msg.value,
    ].join('\n');
    location.href = `mailto:${d.to}?subject=${encodeURIComponent(d.subject)}&body=${encodeURIComponent(body)}`;
  });

  document.querySelectorAll('[data-y]').forEach((el) => { el.textContent = new Date().getFullYear(); });
})();
