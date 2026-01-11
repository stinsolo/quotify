document.addEventListener('DOMContentLoaded', () => {
    const form = document.querySelector('form');
    const input = document.querySelector('input[name="mood"]');
    const button = document.querySelector('button');
    const resultArea = document.querySelector('.result-area');

    if (resultArea) {
        // Simple animation trigger on load if content exists
        setTimeout(() => {
            resultArea.classList.add('visible');
        }, 100);
    }

    form.addEventListener('submit', () => {
        button.textContent = 'Generating...';
        button.disabled = true;
        button.style.opacity = '0.7';
    });
});

function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(() => {
        alert('Quote copied to clipboard!');
    }).catch(err => {
        console.error('Failed to copy: ', err);
    });
}
