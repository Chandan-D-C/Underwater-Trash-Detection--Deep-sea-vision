const API_URL = 'http://127.0.0.1:5000/api';

document.addEventListener('DOMContentLoaded', () => {
    setupNavigation();
    setupUpload();
    setupInteractions();
});

// Navigation Logic
function setupNavigation() {
    const navLinks = document.querySelectorAll('.nav-links a');
    const sections = document.querySelectorAll('.section');
    const startBtn = document.getElementById('start-upload-btn');
    const backBtn = document.getElementById('back-to-home');

    // Handle Nav Clicks
    navLinks.forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const targetId = link.getAttribute('data-section');
            switchSection(targetId);
        });
    });

    // Handle "Upload & Enhance" CTA
    startBtn.addEventListener('click', () => {
        switchSection('upload');
    });

    // Handle Back Button
    backBtn.addEventListener('click', () => {
        switchSection('home');
        resetUpload();
    });
}

function switchSection(sectionId) {
    // Update Nav
    document.querySelectorAll('.nav-links a').forEach(link => {
        link.classList.remove('active');
        if (link.getAttribute('data-section') === sectionId) {
            link.classList.add('active');
        }
    });

    // Update Sections
    document.querySelectorAll('.section').forEach(section => {
        section.classList.remove('active');
        if (section.id === sectionId) {
            section.classList.add('active');
        }
    });

    // Special case for 'Upload' not having a permanent nav link active state if needed
    // or if 'Upload' is treated as a separate mode
}


// Upload Logic
function setupUpload() {
    const dropZone = document.getElementById('drop-zone');
    const fileInput = document.getElementById('file-input');
    const analyseBtn = document.getElementById('analyse-btn');
    const cancelBtn = document.getElementById('cancel-btn');

    let selectedFile = null;

    // Drag & Drop
    dropZone.addEventListener('dragover', (e) => {
        e.preventDefault();
        dropZone.classList.add('dragover');
    });

    dropZone.addEventListener('dragleave', () => {
        dropZone.classList.remove('dragover');
    });

    dropZone.addEventListener('drop', (e) => {
        e.preventDefault();
        dropZone.classList.remove('dragover');
        if (e.dataTransfer.files.length > 0) {
            handleFile(e.dataTransfer.files[0]);
        }
    });

    // Click to Upload
    dropZone.addEventListener('click', () => {
        fileInput.click();
    });

    fileInput.addEventListener('change', (e) => {
        if (e.target.files.length > 0) {
            handleFile(e.target.files[0]);
        }
    });

    analyseBtn.addEventListener('click', startAnalysis);
    cancelBtn.addEventListener('click', resetUpload);
}

function handleFile(file) {
    if (!file || !file.type.match('image.*')) {
        alert('Please select a valid image file (JPG, PNG).');
        return;
    }

    // Show preview state
    selectedFile = file;
    document.getElementById('drop-zone').classList.add('hidden');
    document.getElementById('preview-view').classList.remove('hidden');
    document.getElementById('processing-view').classList.add('hidden');
    document.getElementById('result-view').classList.add('hidden');

    // Display preview image
    const reader = new FileReader();
    reader.onload = (e) => {
        document.getElementById('preview-image-display').src = e.target.result;
    };
    reader.readAsDataURL(file);
}

function startAnalysis() {
    if (!selectedFile) return;

    document.getElementById('preview-view').classList.add('hidden');
    document.getElementById('processing-view').classList.remove('hidden');

    processImage(selectedFile);
}

async function processImage(file) {
    const formData = new FormData();
    formData.append('file', file);
    formData.append('confidence', 0.25); // Default confidence
    formData.append('draw_boxes', 'true');

    try {
        const response = await fetch(`${API_URL}/detect`, {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.message || 'Detection failed');
        }

        showResult(data);

    } catch (error) {
        console.error('Error:', error);
        alert(`Error: ${error.message}`);
        resetUpload();
    }
}

function showResult(data) {
    const processingView = document.getElementById('processing-view');
    const resultView = document.getElementById('result-view');
    const processedImg = document.getElementById('processed-image-display');
    const downloadBtn = document.getElementById('download-btn');

    processingView.classList.add('hidden');
    resultView.classList.remove('hidden');


    console.log("Full API Response:", data);

    if (data.detections && data.detections.length > 0) {
        try {
            console.log("Detections found:", data.detections.length);

            // Find item with highest EIS score
            const topItem = data.detections.reduce((prev, current) => {
                const prevScore = prev.impact_factor?.eis_score || 0;
                const currScore = current.impact_factor?.eis_score || 0;
                return (prevScore > currScore) ? prev : current;
            });

            console.log("Top Item:", topItem);
            const impact = topItem.impact_factor;

            if (!impact) {
                console.error("Impact factor missing on item:", topItem);
                return;
            }

            // Update EIS Card
            const eisText = document.getElementById('eis-score-text');
            const eisDesc = document.getElementById('eis-description');
            const circle = document.getElementById('eis-progress');

            if (eisText) eisText.textContent = impact.eis_score || 0;
            if (eisDesc) eisDesc.textContent = impact.description || "No description available";

            // Update Circle Chart
            if (circle) {
                const score = impact.eis_score || 0;
                circle.setAttribute('stroke-dasharray', `${score}, 100`);

                // Color coding
                if (score >= 80) circle.style.stroke = '#ff4444'; // Red
                else if (score < 40) circle.style.stroke = '#00C851'; // Green
                else circle.style.stroke = '#F26B21'; // Orange
            }

            // Update SPS Card
            const spsSource = document.getElementById('sps-source');
            const spsPrev = document.getElementById('sps-prevention');

            if (spsSource) spsSource.textContent = impact.sps_info?.source || 'Unknown';
            if (spsPrev) spsPrev.textContent = impact.sps_info?.prevention || 'No info available';

            // Populate Detailed List Table
            const listBody = document.getElementById('detection-list-body');
            if (listBody) {
                listBody.innerHTML = ''; // Clear previous
                data.detections.forEach(det => {
                    const row = document.createElement('tr');
                    const imp = det.impact_factor;

                    // Determine score color class
                    let scoreClass = 'score-low';
                    if (imp.eis_score >= 80) scoreClass = 'score-critical';
                    else if (imp.eis_score >= 40) scoreClass = 'score-moderate';

                    row.innerHTML = `
                        <td><span class="class-badge">${det.class}</span></td>
                        <td><span class="score-badge ${scoreClass}">${imp.eis_score}</span></td>
                        <td class="desc-cell">${imp.description}</td>
                        <td>${imp.sps_info.source}</td>
                        <td>${imp.sps_info.prevention}</td>
                    `;
                    listBody.appendChild(row);
                });
            }

        } catch (e) {
            console.error("Error updating UI metrics:", e);
            alert("UI Update Error: " + e.message + "\nPlease take a screenshot of this.");
        }

    } else {
        console.log("No detections in response");
        // Default state
        const els = {
            score: document.getElementById('eis-score-text'),
            desc: document.getElementById('eis-description'),
            source: document.getElementById('sps-source'),
            prev: document.getElementById('sps-prevention'),
            circle: document.getElementById('eis-progress')
        };

        if (els.score) els.score.textContent = '0';
        if (els.desc) els.desc.textContent = 'No trash detected.';
        if (els.source) els.source.textContent = '-';
        if (els.prev) els.prev.textContent = '-';
        if (els.circle) els.circle.setAttribute('stroke-dasharray', '0, 100');
    }

    if (data.annotated_image_url) {
        const imgUrl = `${API_URL.replace('/api', '')}${data.annotated_image_url}?t=${Date.now()}`;
        processedImg.src = imgUrl;

        // Setup Download
        downloadBtn.onclick = () => {
            const link = document.createElement('a');
            link.href = imgUrl;
            link.download = `deep-see-result-${Date.now()}.jpg`;
            document.body.appendChild(link);
            link.click();
            document.body.removeChild(link);
        };
    }
}

// Interaction Logic
function setupInteractions() {
    const resetBtn = document.getElementById('reset-btn');
    if (resetBtn) {
        resetBtn.addEventListener('click', resetUpload);
    }
}

function resetUpload() {
    document.getElementById('drop-zone').classList.remove('hidden');
    document.getElementById('preview-view').classList.add('hidden');
    document.getElementById('processing-view').classList.add('hidden');
    document.getElementById('result-view').classList.add('hidden');
    document.getElementById('file-input').value = '';

    // Clear preview
    document.getElementById('preview-image-display').src = '';
    selectedFile = null;
}
