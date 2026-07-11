document.addEventListener("DOMContentLoaded", function() {
    const modules = document.querySelectorAll(".modules-list li");
    modules.forEach(module => {
        module.addEventListener("click", () => {
            alert(`Opening ${module.textContent} module...`);
        });
    });
});