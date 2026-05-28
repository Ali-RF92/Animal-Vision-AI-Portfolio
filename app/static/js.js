
/* PROGRESS BARS */

document.querySelectorAll(".progress-bar").forEach((bar) => {

    const width = bar.dataset.width;

    bar.style.width = width + "%";
});


/* DRAG & DROP */

const dropZone = document.getElementById("drop-zone");

const fileInput = document.getElementById("file-input");

const previewImage = document.getElementById("preview-image");


// CLICK TO SELECT
dropZone.addEventListener("click", () => {

    fileInput.click();
});


// FILE INPUT PREVIEW
fileInput.addEventListener("change", () => {

    showPreview(fileInput.files[0]);
});


// DRAG OVER
dropZone.addEventListener("dragover", (e) => {

    e.preventDefault();

    dropZone.classList.add("dragging");
});


// DRAG LEAVE
dropZone.addEventListener("dragleave", () => {

    dropZone.classList.remove("dragging");
});


// DROP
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

    if (!file) return;

    const reader = new FileReader();

    reader.onload = (e) => {

        previewImage.src = e.target.result;

        previewImage.style.display = "block";
    };

    reader.readAsDataURL(file);
}



/* LOADING OVERLAY */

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


/* CAMERA RESULT ELEMENTS */

const startAutoBtn = document.getElementById(
    "start-auto-btn"
);

const stopAutoBtn = document.getElementById(
    "stop-auto-btn"
);


let autoPredictionInterval = null;

let isPredicting = false;


const resultCard = document.getElementById(
    "camera-result-card"
);

const resultImage = document.getElementById(
    "camera-result-image"
);

const animalName = document.getElementById(
    "camera-animal-name"
);

const confidenceText = document.getElementById(
    "camera-confidence"
);

const progressBarCamera = document.getElementById(
    "camera-progress-bar"
);

const topPredictionsContainer = document.getElementById(
    "camera-top-predictions"
);


const gradcamOverlay = document.getElementById(
    "gradcam-overlay"
);



/* OPEN CAMERA*/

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


/* CAPTURE & PREDICT*/

captureBtn.addEventListener("click", async () => {

    if (!cameraStream) {

        alert(
            "Please open camera first."
        );

        return;
    }

    const context = cameraCanvas.getContext("2d");

    cameraCanvas.width = cameraVideo.videoWidth;

    cameraCanvas.height = cameraVideo.videoHeight;

    
    /* SMART CENTER CROP */

    // Original video dimensions
    const videoWidth = cameraVideo.videoWidth;

    const videoHeight = cameraVideo.videoHeight;


    // Define crop size
    const cropSize = Math.min(
        videoWidth,
        videoHeight
    ) * 0.7;


    // Center coordinates
    const startX =
        (videoWidth - cropSize) / 2;

    const startY =
        (videoHeight - cropSize) / 2;


    // Output canvas size
    cameraCanvas.width = 224;

    cameraCanvas.height = 224;


    // Draw cropped center area
    context.drawImage(
        cameraVideo,

        // Source crop area
        startX,
        startY,
        cropSize,
        cropSize,

        // Destination canvas
        0,
        0,
        224,
        224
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

                /* SHOW LOADING */

                loadingOverlay.style.display = "flex";

                progressBar.style.width = "30%";

                loadingText.innerText =
                    "Running webcam AI prediction...";


                /* SEND REQUEST */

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


                /* UPDATE RESULT CARD */

                resultCard.style.display = "block";


                /* CAPTURED IMAGE */

                resultImage.src =
                    URL.createObjectURL(blob);


                /* PREDICTION */

                animalName.innerText =
                    data.prediction.animal;


                /* CONFIDENCE */

                confidenceText.innerText =
                    data.prediction.confidence + "%";


                /* MAIN PROGRESS BAR */

                progressBarCamera.style.width =
                    data.prediction.confidence + "%";

                progressBarCamera.innerText =
                    data.prediction.confidence + "%";


                /* TOP PREDICTIONS */

                topPredictionsContainer.innerHTML = "";

                data.prediction.top_predictions.forEach(
                    (item) => {

                        topPredictionsContainer.innerHTML += `

                            <div class="prediction-row">

                                <span>
                                    ${item.animal}
                                </span>

                                <span>
                                    ${item.confidence}%
                                </span>

                            </div>

                            <div class="mini-progress">

                                <div
                                    class="mini-progress-fill"
                                    style="width:${item.confidence}%"
                                ></div>

                            </div>
                        `;
                    }
                );

                
                /* UPDATE GRADCAM OVERLAY */

                if (data.gradcam) {

                    gradcamOverlay.src =
                        data.gradcam + "?t=" + new Date().getTime();
                }


                /* FINISH LOADING */

                progressBar.style.width = "100%";

                loadingText.innerText =
                    "Prediction completed";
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

                setTimeout(() => {

                    loadingOverlay.style.display = "none";

                }, 600);
            }

        },
        "image/jpeg"
    );
});



/* THEME TOGGLE */

const themeToggle = document.getElementById(
    "theme-toggle"
);

themeToggle.addEventListener("click", () => {

    document.body.classList.toggle(
        "light-mode"
    );
});


/* AUTO LIVE PREDICTION */


async function captureAndPredict() {

    if (!cameraStream) {

        return;
    }

    // Prevent overlapping requests
    if (isPredicting) {

        return;
    }

    isPredicting = true;

    const context = cameraCanvas.getContext("2d");

    cameraCanvas.width = cameraVideo.videoWidth;

    cameraCanvas.height = cameraVideo.videoHeight;

    
    /* SMART CENTER CROP */

    // Original video dimensions
    const videoWidth = cameraVideo.videoWidth;

    const videoHeight = cameraVideo.videoHeight;


    // Define crop size
    const cropSize = Math.min(
        videoWidth,
        videoHeight
    ) * 0.7;


    // Center coordinates
    const startX =
        (videoWidth - cropSize) / 2;

    const startY =
        (videoHeight - cropSize) / 2;


    // Output canvas size
    cameraCanvas.width = 224;

    cameraCanvas.height = 224;


    // Draw cropped center area
    context.drawImage(
        cameraVideo,

        // Source crop area
        startX,
        startY,
        cropSize,
        cropSize,

        // Destination canvas
        0,
        0,
        224,
        224
    );



    cameraCanvas.toBlob(
        async (blob) => {

            const formData = new FormData();

            formData.append(
                "file",
                blob,
                "auto_capture.jpg"
            );

            try {

                const response = await fetch(
                    "/api/v1/predict",
                    {
                        method: "POST",
                        body: formData
                    }
                );

                const data = await response.json();

                // SHOW RESULT CARD
                resultCard.style.display = "block";

                // UPDATE IMAGE
                resultImage.src =
                    URL.createObjectURL(blob);

                // UPDATE PREDICTION
                animalName.innerText =
                    data.prediction.animal;

                // UPDATE CONFIDENCE
                confidenceText.innerText =
                    data.prediction.confidence + "%";

                // UPDATE MAIN BAR
                progressBarCamera.style.width =
                    data.prediction.confidence + "%";

                progressBarCamera.innerText =
                    data.prediction.confidence + "%";

                // UPDATE TOP PREDICTIONS
                topPredictionsContainer.innerHTML = "";

                data.prediction.top_predictions.forEach(
                    (item) => {

                        topPredictionsContainer.innerHTML += `

                            <div class="prediction-row">

                                <span>
                                    ${item.animal}
                                </span>

                                <span>
                                    ${item.confidence}%
                                </span>

                            </div>

                            <div class="mini-progress">

                                <div
                                    class="mini-progress-fill"
                                    style="width:${item.confidence}%"
                                ></div>

                            </div>
                        `;
                    }
                );

            }

            catch (error) {

                console.error(
                    "Auto prediction failed:",
                    error
                );
            }

            finally {

                isPredicting = false;
            }

        },
        "image/jpeg"
    );
}



/* START AUTO DETECTION */

startAutoBtn.addEventListener("click", () => {

    if (!cameraStream) {

        alert(
            "Please open camera first."
        );

        return;
    }

    // Avoid duplicate intervals
    if (autoPredictionInterval) {

        return;
    }

    autoPredictionInterval = setInterval(
        captureAndPredict,
        2000
    );

    console.log(
        "Auto detection started"
    );
});



/* STOP AUTO DETECTION */

stopAutoBtn.addEventListener("click", () => {

    clearInterval(
        autoPredictionInterval
    );

    autoPredictionInterval = null;

    console.log(
        "Auto detection stopped"
    );
});

