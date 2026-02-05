document.addEventListener('DOMContentLoaded', () => {
    // Add any client-side interactivity here
    console.log("Royal Cake Paradise Loaded");

    // Fade out flash messages
    const flashMessages = document.querySelectorAll('.alert');
    if (flashMessages) {
        setTimeout(() => {
            flashMessages.forEach(msg => {
                msg.style.opacity = '0';
                setTimeout(() => msg.remove(), 500);
            });
        }, 3000);
    }
});
