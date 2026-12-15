(() => {
    const sidebar = document.getElementById('city-sidebar');
    const scrim = document.querySelector('.city-sidebar-scrim');
    const menuToggle = document.querySelector('[data-sidebar-toggle]');

    if (!sidebar || !scrim || !menuToggle) return;

    const closeSidebar = () => {
        sidebar.classList.remove('is-open');
        scrim.classList.remove('is-visible');
        menuToggle.setAttribute('aria-expanded', 'false');
    };

    menuToggle.addEventListener('click', () => {
        const isOpen = sidebar.classList.toggle('is-open');
        scrim.classList.toggle('is-visible', isOpen);
        menuToggle.setAttribute('aria-expanded', String(isOpen));
    });
    scrim.addEventListener('click', closeSidebar);
    document.addEventListener('keydown', (event) => {
        if (event.key === 'Escape') closeSidebar();
    });
})();
