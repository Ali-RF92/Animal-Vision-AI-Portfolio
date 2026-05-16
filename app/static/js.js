document.querySelectorAll(".progress-bar").forEach((bar) => {

    const width = bar.dataset.width;

    bar.style.width = width + "%";

});



 /* Drag and Drop*/
const dropZone = document.getElementById("drop-zone");
const fileInput = document.getElementById("file-input");
const previewImage = document.getElementById("preview-image");


// CLICK TO SELECT
dropZone.addEventListener("click", () => {fileInput.click();});


// FILE INPUT PREVIEW
fileInput.addEventListener("change", () => {showPreview(fileInput.files[0]);});


// DRAG EVENTS
dropZone.addEventListener("dragover", (e) => {
                                                e.preventDefault();
                                                dropZone.classList.add("dragging");
                                                });

dropZone.addEventListener("dragleave", () => {dropZone.classList.remove("dragging");});

dropZone.addEventListener("drop", (e) => {
                                            e.preventDefault();
                                            dropZone.classList.remove("dragging");
                                            const file = e.dataTransfer.files[0];
                                            if (!file) return;
                                            fileInput.files = e.dataTransfer.files;
                                            showPreview(file);

                                        });



// PREVIEW FUNCTION
function showPreview(file) {

    if (!file) return
    const reader = new FileReader();
    reader.onload = (e) => {
        previewImage.src = e.target.result;
        previewImage.style.display = "block";

    };

    reader.readAsDataURL(file);

}