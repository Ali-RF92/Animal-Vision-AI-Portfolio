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



// LOADING OVERLAY
const uploadForm = document.getElementById("upload-form");
const loadingOverlay = document.getElementById("loading-overlay");
const loadingText = document.getElementById("loading-text");
const progressBar = document.getElementById("ai-progress-bar");


uploadForm.addEventListener("submit", () => {

    loadingOverlay.style.display = "flex";

    const steps = [

        {
            text: "Uploading image...",
            progress: 20,
            step: "step-1"
        },

        {
            text: "Running neural network...",
            progress: 40,
            step: "step-2"
        },

        {
            text: "Generating attention map...",
            progress: 65,
            step: "step-3"
        },

        {
            text: "Running ELA analysis...",
            progress: 85,
            step: "step-4"
        },

        {
            text: "Finalizing AI result...",
            progress: 100,
            step: "step-5"
        }
    ];


    let current = 0;


    function runStep() {

        if (current >= steps.length) {
            return;
        }

        const data = steps[current];

        loadingText.innerText = data.text;

        progressBar.style.width = data.progress + "%";

        document
            .querySelectorAll(".ai-step")
            .forEach((step) => {

                step.classList.remove("active");
            });

        document
            .getElementById(data.step)
            .classList.add("active");

        current++;

        setTimeout(runStep, 1400);
    }

    runStep();

});


/* CAMERA FUNCTIONALITY */

const cameraVideo = document.getElementById("camera-video");

const cameraCanvas = document.getElementById("camera-canvas");

const startCameraBtn = document.getElementById("start-camera-btn");

const captureBtn = document.getElementById("capture-btn");


let cameraStream = null;


// OPEN CAMERA
startCameraBtn.addEventListener("click", async () => {

    try {

        cameraStream = await navigator
            .mediaDevices
            .getUserMedia({
                video: true
            });

        cameraVideo.srcObject = cameraStream;

    }

    catch (error) {

        console.error(
            "Camera access failed:",
            error
        );

        alert(
            "Could not access webcam."
        );
    }
});


// CAPTURE IMAGE
captureBtn.addEventListener("click", async () => {

    if (!cameraStream) {

        alert("Please open camera first.");

        return;
    }

    const context = cameraCanvas.getContext("2d");

    cameraCanvas.width = cameraVideo.videoWidth;

    cameraCanvas.height = cameraVideo.videoHeight;

    context.drawImage(
        cameraVideo,
        0,
        0,
        cameraCanvas.width,
        cameraCanvas.height
    );

    cameraCanvas.toBlob(
        async (blob) => {

            const formData = new FormData();

            formData.append(
                "file",
                blob,
                "camera_capture.jpg"
            );

            try {

                loadingOverlay.style.display = "flex";

                const response = await fetch(
                    "/api/v1/predict",
                    {
                        method: "POST",
                        body: formData
                    }
                );

                const data = await response.json();

                console.log(
                    "Prediction Result:",
                    data
                );

                alert(
                    `Prediction: ${data.prediction.animal}`
                );

            }

            catch (error) {

                console.error(
                    "Prediction failed:",
                    error
                );

                alert(
                    "Prediction failed."
                );
            }

            finally {

                loadingOverlay.style.display = "none";
            }

        },
        "image/jpeg"
    );
});


const themeToggle = document.getElementById("theme-toggle");

themeToggle.addEventListener("click", () => {

    document.body.classList.toggle("light-mode");

});