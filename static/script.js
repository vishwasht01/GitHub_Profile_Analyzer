document.addEventListener('DOMContentLoaded', () => {
    // Animate heading on hover
    const heading = document.getElementById('main-heading');
    heading.addEventListener('mouseenter', () => {
        heading.style.color = '#357ab7';
        heading.style.letterSpacing = '3px';
    });
    heading.addEventListener('mouseleave', () => {
        heading.style.color = '#6c38bd';
        heading.style.letterSpacing = '1px';
    });

    // Input field: highlight when typing
    const usernameInput = document.getElementById('username');
    usernameInput.addEventListener('input', () => {
        if (usernameInput.value.trim().length > 0) {
            usernameInput.style.borderColor = '#6e8efb';
        } else {
            usernameInput.style.borderColor = '#b4aee8';
        }
    });

    // Fun animation after pressing Search
    const form = document.getElementById('profile-form');
    const searchBtn = document.getElementById('search-btn');
    form.addEventListener('submit', e => {
        searchBtn.textContent = "🔎 Searching...";
        searchBtn.disabled = true;
        searchBtn.style.transform = "scale(1.08)";
        setTimeout(() => {
            searchBtn.disabled = false;
            searchBtn.textContent = "Search";
            searchBtn.style.transform = "scale(1)";
        }, 1500);
    });
});
