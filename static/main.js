/* PAGE TRANSITION */

const transition = document.getElementById("pageTransition");
const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
let isTransitioning = false;

document.querySelectorAll('a[href^="/"]').forEach(link => {
    link.addEventListener("click", event => {
        // Let the browser handle "open in a new tab" clicks
        if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
        if (reducedMotion.matches) return;

        event.preventDefault();

        if (isTransitioning || link.pathname === window.location.pathname) return;

        isTransitioning = true;
        transition.classList.add("enter");
        setTimeout(() => { window.location.href = link.href; }, 500);
    });
});

// Also runs when the visitor comes back with the browser's Back button
window.addEventListener("pageshow", () => {
    transition.classList.remove("enter");
    isTransitioning = false;
});


/* VIDEO PLAYER */

const modal = document.getElementById("videoModal");

if (modal) {
    const player = modal.querySelector(".modal-player");

    document.querySelectorAll("[data-video]").forEach(card => {
        card.addEventListener("click", () => {
            const frame = document.createElement("iframe");
            frame.src = `https://drive.google.com/file/d/${card.dataset.video}/preview`;
            frame.allow = "autoplay; fullscreen";
            frame.title = card.querySelector(".video-title").textContent;

            player.replaceChildren(frame);
            modal.classList.toggle("wide", card.classList.contains("wide"));
            modal.showModal();
        });
    });

    modal.querySelector(".modal-close").addEventListener("click", () => modal.close());

    // A click on the dark area around the video closes it
    modal.addEventListener("click", event => {
        if (event.target === modal) modal.close();
    });

    // Removing the iframe stops the sound
    modal.addEventListener("close", () => player.replaceChildren());
}
