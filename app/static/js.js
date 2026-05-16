document.querySelectorAll(".progress-bar").forEach((bar) => {

    const width = bar.dataset.width;

    bar.style.width = width + "%";

});