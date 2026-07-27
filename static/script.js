// ============================================================
// script.js — Plant Disease Detection App
// ============================================================
// Purpose: Handles all frontend interactivity:
//   - Drag and drop image upload
//   - Image preview
//   - Sending image to Flask backend (/predict)
//   - Displaying prediction results dynamically
// ============================================================

// ── Get references to all HTML elements we need ────────────
const uploadArea       = document.getElementById('upload-area');
const fileInput        = document.getElementById('file-input');
const previewContainer = document.getElementById('preview-container');
const previewImage     = document.getElementById('preview-image');
const previewFilename  = document.getElementById('preview-filename');
const changeImageBtn   = document.getElementById('change-image-btn');
const predictBtn       = document.getElementById('predict-btn');
const loadingSection   = document.getElementById('loading-section');
const resultsSection   = document.getElementById('results-section');
const errorSection     = document.getElementById('error-section');
const errorMessage     = document.getElementById('error-message');

// Keep track of the selected file
let selectedFile = null;

// ============================================================
// SECTION 1: FILE UPLOAD HANDLING
// ============================================================

// ── Click on upload area → open file picker ─────────────────
uploadArea.addEventListener('click', () => {
  fileInput.click();
});

// ── User selects a file from the file picker ────────────────
fileInput.addEventListener('change', (event) => {
  const file = event.target.files[0];
  if (file) {
    handleFileSelected(file);
  }
});

// ── Drag and Drop: dragover → highlight the drop zone ───────
uploadArea.addEventListener('dragover', (event) => {
  event.preventDefault();                  // Prevent browser default (open file)
  uploadArea.classList.add('drag-over');   // Add visual highlight
});

// ── Drag leaves the upload area → remove highlight ──────────
uploadArea.addEventListener('dragleave', () => {
  uploadArea.classList.remove('drag-over');
});

// ── File dropped → process it ───────────────────────────────
uploadArea.addEventListener('drop', (event) => {
  event.preventDefault();                     // Prevent browser default
  uploadArea.classList.remove('drag-over');   // Remove highlight

  const file = event.dataTransfer.files[0];  // Get the dropped file
  if (file) {
    handleFileSelected(file);
  }
});

// ── "Change Image" button → reopen file picker ──────────────
changeImageBtn.addEventListener('click', (event) => {
  event.stopPropagation(); // Don't trigger uploadArea click
  fileInput.value = '';    // Clear previous selection
  fileInput.click();
});


/**
 * handleFileSelected()
 * Called whenever a file is chosen (via click or drag & drop).
 * Validates the file type, shows a preview, and enables the predict button.
 *
 * @param {File} file - The File object from the input or drop event
 */
function handleFileSelected(file) {
  // Validate file type
  const allowedTypes = ['image/jpeg', 'image/jpg', 'image/png', 'image/webp', 'image/bmp'];
  if (!allowedTypes.includes(file.type)) {
    showError('Invalid file type. Please upload a JPG, PNG, WEBP, or BMP image.');
    return;
  }

  // Validate file size (max 16 MB)
  const maxSizeMB = 16;
  if (file.size > maxSizeMB * 1024 * 1024) {
    showError(`File is too large. Maximum allowed size is ${maxSizeMB} MB.`);
    return;
  }

  // Store the selected file globally
  selectedFile = file;

  // Show image preview using FileReader
  const reader = new FileReader();
  reader.onload = (e) => {
    previewImage.src = e.target.result;      // Set preview image source
    previewFilename.textContent = file.name; // Show filename
    previewContainer.style.display = 'block'; // Show preview container
  };
  reader.readAsDataURL(file); // Read file as a data URL for preview

  // Hide previous results and errors
  hideResults();
  hideError();

  // Enable the predict button
  predictBtn.disabled = false;
  predictBtn.innerHTML = `
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none"
         stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
      <path d="M9 12l2 2 4-4"/>
      <circle cx="12" cy="12" r="10"/>
    </svg>
    Predict Disease
  `;
}


// ============================================================
// SECTION 2: PREDICTION (Fetch API call to Flask backend)
// ============================================================

// ── "Predict Disease" button clicked ────────────────────────
predictBtn.addEventListener('click', async () => {
  // Make sure a file is selected before proceeding
  if (!selectedFile) {
    showError('Please select or drop a leaf image first.');
    return;
  }

  // ── Start loading state ────────────────────────────────────
  setLoadingState(true);
  hideResults();
  hideError();

  try {
    // Build FormData object with the image file
    const formData = new FormData();
    formData.append('image', selectedFile);

    // Send POST request to Flask backend
    const response = await fetch('/predict', {
      method: 'POST',
      body: formData
      // Note: Do NOT set Content-Type header — browser sets it automatically
      //       with the correct multipart/form-data boundary
    });

    // Parse the JSON response
    const data = await response.json();

    // ── Handle response ────────────────────────────────────
    if (data.success) {
      displayResults(data);  // Show the prediction results
    } else {
      showError(data.error || 'An unexpected error occurred. Please try again.');
    }

  } catch (networkError) {
    // Network error (server not running, connection refused, etc.)
    showError(
      'Could not connect to the server. Make sure the Flask app is running (python app.py).'
    );
  } finally {
    // Always stop loading state
    setLoadingState(false);
  }
});


// ============================================================
// SECTION 3: DISPLAY RESULTS
// ============================================================

/**
 * displayResults()
 * Takes the JSON response from the Flask backend and
 * dynamically builds and shows the results UI.
 *
 * @param {Object} data - The prediction result object from /predict
 */
function displayResults(data) {
  const isHealthy = data.is_healthy;

  // ── 1. Result Banner (Green for healthy, Red for diseased) ──
  const resultBanner = document.getElementById('result-banner');
  const bannerIcon   = document.getElementById('banner-icon');
  const bannerTitle  = document.getElementById('banner-title');
  const bannerSub    = document.getElementById('banner-subtitle');

  resultBanner.className = `result-banner ${isHealthy ? 'healthy' : 'diseased'}`;

  if (isHealthy) {
    bannerIcon.innerHTML = `
      <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none"
           stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
        <path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/>
        <polyline points="22 4 12 14.01 9 11.01"/>
      </svg>`;
    bannerTitle.textContent = `✅ ${data.plant_name} — Healthy Plant!`;
    bannerSub.textContent   = 'Great news! No disease detected. Keep up the good care.';
  } else {
    bannerIcon.innerHTML = `
      <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none"
           stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
        <triangle points="10.29 3.86 1.82 18 22.18 18"/>
        <path d="M10.29 3.86L1.82 18h20.36l-8.47-14.14z"/>
        <line x1="12" y1="9" x2="12" y2="13"/>
        <line x1="12" y1="17" x2="12.01" y2="17"/>
      </svg>`;
    bannerTitle.textContent = `⚠️ Disease Detected: ${data.disease_name}`;
    bannerSub.textContent   = `Plant: ${data.plant_name}`;
  }

  // ── 2. Stats Row ────────────────────────────────────────────
  document.getElementById('stat-plant').textContent    = data.plant_name;
  document.getElementById('stat-disease').textContent  = data.disease_name;
  document.getElementById('stat-confidence').textContent = `${data.confidence}%`;

  // Animate confidence bar
  const bar = document.getElementById('confidence-bar');
  setTimeout(() => {
    bar.style.width = `${data.confidence}%`;
  }, 100);

  // Color the confidence bar based on value
  if (data.confidence >= 80) {
    bar.style.background = 'linear-gradient(90deg, #4ade80, #16a34a)'; // Green — high confidence
  } else if (data.confidence >= 60) {
    bar.style.background = 'linear-gradient(90deg, #fbbf24, #d97706)'; // Amber — medium
  } else {
    bar.style.background = 'linear-gradient(90deg, #f87171, #dc2626)'; // Red — low confidence
  }

  // ── 3. Description ──────────────────────────────────────────
  document.getElementById('description-text').textContent = data.description;

  // ── 4. Symptoms List ────────────────────────────────────────
  const symptomsTitle = document.getElementById('symptoms-title');
  const symptomsList  = document.getElementById('symptoms-list');

  symptomsTitle.textContent = isHealthy ? '🌱 Plant Status' : '🔍 Symptoms';
  symptomsList.className    = isHealthy ? 'info-list care-list' : 'info-list symptoms-list';
  renderList(symptomsList, data.symptoms);

  // ── 5. Treatment List ───────────────────────────────────────
  const treatmentSection = document.getElementById('treatment-section');
  if (isHealthy) {
    // Hide treatment for healthy plants
    treatmentSection.style.display = 'none';
  } else {
    treatmentSection.style.display = 'block';
    renderList(document.getElementById('treatment-list'), data.treatment);
  }

  // ── 6. Prevention List ──────────────────────────────────────
  const preventionTitle = document.getElementById('prevention-title');
  preventionTitle.textContent = isHealthy ? '💚 Care Tips' : '🛡️ Prevention Tips';
  renderList(document.getElementById('prevention-list'), data.prevention);

  // ── 7. Show the results section ─────────────────────────────
  resultsSection.style.display = 'block';

  // Smooth scroll to results
  setTimeout(() => {
    resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }, 200);
}


/**
 * renderList()
 * Creates <li> elements from an array of strings and inserts them
 * into the given <ul> element.
 *
 * @param {HTMLElement} listEl - The <ul> element to populate
 * @param {string[]} items     - Array of strings to display as list items
 */
function renderList(listEl, items) {
  listEl.innerHTML = ''; // Clear previous items
  if (!items || items.length === 0) {
    listEl.innerHTML = '<li>No information available.</li>';
    return;
  }
  items.forEach(item => {
    const li = document.createElement('li');
    li.textContent = item;
    listEl.appendChild(li);
  });
}


// ============================================================
// SECTION 4: UI STATE HELPERS
// ============================================================

/**
 * setLoadingState()
 * Shows or hides the loading spinner and disables the predict button.
 *
 * @param {boolean} isLoading - true to show loading, false to hide
 */
function setLoadingState(isLoading) {
  if (isLoading) {
    loadingSection.style.display = 'block';
    predictBtn.disabled = true;
    predictBtn.innerHTML = `
      <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none"
           stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"
           style="animation: spin 1s linear infinite;">
        <path d="M21 12a9 9 0 11-6.219-8.56"/>
      </svg>
      Analyzing...
    `;
  } else {
    loadingSection.style.display = 'none';
    predictBtn.disabled = false;
    predictBtn.innerHTML = `
      <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none"
           stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
        <path d="M9 12l2 2 4-4"/>
        <circle cx="12" cy="12" r="10"/>
      </svg>
      Predict Disease
    `;
  }
}

/**
 * showError()
 * Displays a user-friendly error message.
 *
 * @param {string} message - Error message to display
 */
function showError(message) {
  errorMessage.textContent = message;
  errorSection.style.display = 'block';
  errorSection.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

/**
 * hideError()
 * Hides the error message section.
 */
function hideError() {
  errorSection.style.display = 'none';
  errorMessage.textContent = '';
}

/**
 * hideResults()
 * Hides the prediction results section.
 */
function hideResults() {
  resultsSection.style.display = 'none';
  // Reset confidence bar
  const bar = document.getElementById('confidence-bar');
  if (bar) bar.style.width = '0%';
}
