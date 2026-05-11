// MiMo Multi-Agent System — Dashboard JS

document.addEventListener('DOMContentLoaded', () => {
    console.log('🐝 MiMo Multi-Agent Dashboard loaded');

    // Simulate live updates
    animateCounters();
    startLiveUpdates();
});

function animateCounters() {
    const values = document.querySelectorAll('.stat-card-value');
    values.forEach(el => {
        const text = el.textContent;
        const hasB = text.includes('B');
        const hasM = text.includes('M');
        let target = parseFloat(text);

        if (hasB) target *= 1000;
        if (hasM) { /* already in millions */ }

        let current = 0;
        const duration = 1500;
        const step = target / (duration / 16);

        const animate = () => {
            current += step;
            if (current >= target) {
                el.textContent = text;
                return;
            }
            if (hasB) {
                el.textContent = (current / 1000).toFixed(1) + 'B';
            } else if (hasM) {
                el.textContent = Math.round(current) + 'M';
            } else {
                el.textContent = Math.round(current);
            }
            requestAnimationFrame(animate);
        };
        animate();
    });
}

function startLiveUpdates() {
    // Simulate token counter incrementing
    setInterval(() => {
        const bars = document.querySelectorAll('.bar-fill, .progress-fill');
        bars.forEach(bar => {
            const current = parseFloat(bar.style.width);
            const newWidth = Math.min(100, current + Math.random() * 0.5);
            bar.style.width = newWidth + '%';
        });
    }, 5000);
}
