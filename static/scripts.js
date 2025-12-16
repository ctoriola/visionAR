/**
 * VisionAR - Client-side JavaScript
 * Handles user interactions, AR overlay, and real-time detection updates
 */

// Global state management
const AppState = {
    isDetecting: false,
    detections: [],
    lastAnnouncedObjects: new Set(),
    autoAnnounce: false,
    settings: {
        highContrast: false,
        largeText: false,
        confidenceThreshold: 0.5
    }
};

// DOM element references (cached for performance)
const Elements = {
    startBtn: null,
    stopBtn: null,
    speakBtn: null,
    settingsToggle: null,
    settingsPanel: null,
    detectionStatus: null,
    objectCount: null,
    detectionsList: null,
    videoFeed: null,
    arOverlay: null,
    loadingIndicator: null,
    toast: null,
    toastMessage: null
};

/**
 * Initialize the application when DOM is ready
 */
document.addEventListener('DOMContentLoaded', () => {
    console.log('VisionAR initializing...');
    
    // Cache DOM elements
    cacheElements();
    
    // Set up event listeners
    setupEventListeners();
    
    // Initialize AR canvas
    initializeARCanvas();
    
    // Load saved settings from localStorage
    loadSettings();
    
    // Start polling for detections
    startDetectionPolling();
    
    // Hide loading indicator after video loads
    Elements.videoFeed.addEventListener('load', () => {
        hideLoading();
    });
    
    console.log('VisionAR ready!');
    showToast('Application ready. Press S to start detection.', 'info');
});

/**
 * Cache DOM element references for better performance
 */
function cacheElements() {
    Elements.startBtn = document.getElementById('start-btn');
    Elements.stopBtn = document.getElementById('stop-btn');
    Elements.speakBtn = document.getElementById('speak-btn');
    Elements.settingsToggle = document.getElementById('settings-toggle');
    Elements.settingsPanel = document.getElementById('settings-panel');
    Elements.detectionStatus = document.getElementById('detection-status');
    Elements.objectCount = document.getElementById('object-count');
    Elements.detectionsList = document.getElementById('detections-list');
    Elements.videoFeed = document.getElementById('video-feed');
    Elements.arOverlay = document.getElementById('ar-overlay');
    Elements.loadingIndicator = document.getElementById('loading-indicator');
    Elements.toast = document.getElementById('toast');
    Elements.toastMessage = document.getElementById('toast-message');
}

/**
 * Set up all event listeners for buttons and keyboard shortcuts
 */
function setupEventListeners() {
    // Button click handlers
    Elements.startBtn.addEventListener('click', startDetection);
    Elements.stopBtn.addEventListener('click', stopDetection);
    Elements.speakBtn.addEventListener('click', speakDetections);
    Elements.settingsToggle.addEventListener('click', toggleSettings);
    
    // Settings checkboxes
    document.getElementById('auto-announce').addEventListener('change', (e) => {
        AppState.autoAnnounce = e.target.checked;
        saveSettings();
        showToast(`Auto-announce ${e.target.checked ? 'enabled' : 'disabled'}`, 'info');
    });
    
    document.getElementById('high-contrast').addEventListener('change', (e) => {
        AppState.settings.highContrast = e.target.checked;
        document.body.classList.toggle('high-contrast', e.target.checked);
        saveSettings();
    });
    
    document.getElementById('large-text').addEventListener('change', (e) => {
        AppState.settings.largeText = e.target.checked;
        document.body.classList.toggle('large-text', e.target.checked);
        saveSettings();
    });
    
    // Confidence threshold slider
    const confidenceSlider = document.getElementById('confidence-threshold');
    confidenceSlider.addEventListener('input', (e) => {
        const value = e.target.value;
        document.getElementById('confidence-value').textContent = `${value}%`;
        AppState.settings.confidenceThreshold = value / 100;
        saveSettings();
    });
    
    // Keyboard shortcuts
    document.addEventListener('keydown', handleKeyboardShortcuts);
    
    // Help section toggle
    const helpSection = document.querySelector('.help-section');
    helpSection.addEventListener('toggle', (e) => {
        if (e.target.open) {
            showToast('Keyboard shortcuts displayed', 'info');
        }
    });
}

/**
 * Handle keyboard shortcuts for accessibility
 * @param {KeyboardEvent} event - Keyboard event
 */
function handleKeyboardShortcuts(event) {
    // Don't trigger shortcuts if user is typing in an input
    if (event.target.tagName === 'INPUT' || event.target.tagName === 'TEXTAREA') {
        return;
    }
    
    const key = event.key.toLowerCase();
    
    switch(key) {
        case 's':
            event.preventDefault();
            if (!AppState.isDetecting) startDetection();
            break;
        case 'x':
            event.preventDefault();
            if (AppState.isDetecting) stopDetection();
            break;
        case 'a':
            event.preventDefault();
            speakDetections();
            break;
        case 't':
            event.preventDefault();
            toggleSettings();
            break;
        case 'h':
            event.preventDefault();
            document.querySelector('.help-section').toggleAttribute('open');
            break;
        case 'escape':
            event.preventDefault();
            closeAllPanels();
            break;
    }
}

/**
 * Start object detection
 */
async function startDetection() {
    try {
        showLoading();
        
        const response = await fetch('/start_detection', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' }
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            AppState.isDetecting = true;
            updateUIState();
            showToast('Detection started', 'success');
            
            // Announce via screen reader
            announceToScreenReader('Object detection started');
        }
    } catch (error) {
        console.error('Error starting detection:', error);
        showToast('Failed to start detection', 'error');
    } finally {
        hideLoading();
    }
}

/**
 * Stop object detection
 */
async function stopDetection() {
    try {
        const response = await fetch('/stop_detection', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' }
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            AppState.isDetecting = false;
            updateUIState();
            showToast('Detection stopped', 'info');
            
            // Announce via screen reader
            announceToScreenReader('Object detection stopped');
        }
    } catch (error) {
        console.error('Error stopping detection:', error);
        showToast('Failed to stop detection', 'error');
    }
}

/**
 * Speak detected objects using TTS
 */
async function speakDetections() {
    try {
        const response = await fetch('/speak_detections', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' }
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            showToast('Announcing objects...', 'info');
        }
    } catch (error) {
        console.error('Error speaking detections:', error);
        showToast('Failed to announce objects', 'error');
    }
}

/**
 * Toggle settings panel visibility
 */
function toggleSettings() {
    const isHidden = Elements.settingsPanel.hidden;
    Elements.settingsPanel.hidden = !isHidden;
    Elements.settingsToggle.setAttribute('aria-expanded', isHidden);
    
    if (isHidden) {
        showToast('Settings panel opened', 'info');
    }
}

/**
 * Close all open panels
 */
function closeAllPanels() {
    Elements.settingsPanel.hidden = true;
    Elements.settingsToggle.setAttribute('aria-expanded', 'false');
    document.querySelector('.help-section').removeAttribute('open');
}

/**
 * Update UI based on current state
 */
function updateUIState() {
    if (AppState.isDetecting) {
        Elements.startBtn.disabled = true;
        Elements.stopBtn.disabled = false;
        Elements.detectionStatus.textContent = 'Active';
        Elements.detectionStatus.classList.add('active');
    } else {
        Elements.startBtn.disabled = false;
        Elements.stopBtn.disabled = true;
        Elements.detectionStatus.textContent = 'Inactive';
        Elements.detectionStatus.classList.remove('active');
    }
}

/**
 * Poll for detection updates from the server
 */
function startDetectionPolling() {
    setInterval(async () => {
        if (!AppState.isDetecting) return;
        
        try {
            const response = await fetch('/get_detections');
            const data = await response.json();
            
            if (data.detections) {
                updateDetections(data.detections);
            }
        } catch (error) {
            console.error('Error fetching detections:', error);
        }
    }, 500); // Poll every 500ms
}

/**
 * Update detections display and AR overlay
 * @param {Array} detections - Array of detected objects
 */
function updateDetections(detections) {
    AppState.detections = detections;
    
    // Update object count
    Elements.objectCount.textContent = detections.length;
    
    // Update detections list
    updateDetectionsList(detections);
    
    // Update AR overlay
    updateAROverlay(detections);
    
    // Auto-announce new objects if enabled
    if (AppState.autoAnnounce) {
        checkForNewObjects(detections);
    }
}

/**
 * Update the detections list display
 * @param {Array} detections - Array of detected objects
 */
function updateDetectionsList(detections) {
    if (detections.length === 0) {
        Elements.detectionsList.innerHTML = '<p class="empty-state">No objects detected</p>';
        return;
    }
    
    // Group detections by class
    const grouped = {};
    detections.forEach(det => {
        if (!grouped[det.class]) {
            grouped[det.class] = [];
        }
        grouped[det.class].push(det);
    });
    
    // Build HTML
    let html = '<ul class="detection-items">';
    for (const [className, items] of Object.entries(grouped)) {
        const avgConfidence = items.reduce((sum, item) => sum + item.confidence, 0) / items.length;
        html += `
            <li class="detection-item">
                <span class="detection-name">${className}</span>
                <span class="detection-count">${items.length}x</span>
                <span class="detection-confidence">${(avgConfidence * 100).toFixed(0)}%</span>
            </li>
        `;
    }
    html += '</ul>';
    
    Elements.detectionsList.innerHTML = html;
}

/**
 * Initialize AR overlay canvas
 */
function initializeARCanvas() {
    const canvas = Elements.arOverlay;
    const video = Elements.videoFeed;
    
    // Match canvas size to video
    function resizeCanvas() {
        canvas.width = video.clientWidth;
        canvas.height = video.clientHeight;
    }
    
    resizeCanvas();
    window.addEventListener('resize', resizeCanvas);
}

/**
 * Update AR overlay with detection visualizations
 * @param {Array} detections - Array of detected objects
 */
function updateAROverlay(detections) {
    const canvas = Elements.arOverlay;
    const ctx = canvas.getContext('2d');
    
    // Clear canvas
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    
    // Draw AR elements for each detection
    detections.forEach((det, index) => {
        // Calculate scaled coordinates
        const scaleX = canvas.width / 640;  // Assuming 640px video width
        const scaleY = canvas.height / 480; // Assuming 480px video height
        
        const x = det.bbox[0] * scaleX;
        const y = det.bbox[1] * scaleY;
        const width = (det.bbox[2] - det.bbox[0]) * scaleX;
        const height = (det.bbox[3] - det.bbox[1]) * scaleY;
        
        // Draw AR corner markers (futuristic style)
        ctx.strokeStyle = '#00ff00';
        ctx.lineWidth = 3;
        const cornerSize = 20;
        
        // Top-left corner
        ctx.beginPath();
        ctx.moveTo(x, y + cornerSize);
        ctx.lineTo(x, y);
        ctx.lineTo(x + cornerSize, y);
        ctx.stroke();
        
        // Top-right corner
        ctx.beginPath();
        ctx.moveTo(x + width - cornerSize, y);
        ctx.lineTo(x + width, y);
        ctx.lineTo(x + width, y + cornerSize);
        ctx.stroke();
        
        // Bottom-left corner
        ctx.beginPath();
        ctx.moveTo(x, y + height - cornerSize);
        ctx.lineTo(x, y + height);
        ctx.lineTo(x + cornerSize, y + height);
        ctx.stroke();
        
        // Bottom-right corner
        ctx.beginPath();
        ctx.moveTo(x + width - cornerSize, y + height);
        ctx.lineTo(x + width, y + height);
        ctx.lineTo(x + width, y + height - cornerSize);
        ctx.stroke();
        
        // Draw connecting line to center
        const centerX = x + width / 2;
        const centerY = y + height / 2;
        
        ctx.strokeStyle = 'rgba(0, 255, 0, 0.3)';
        ctx.lineWidth = 1;
        ctx.beginPath();
        ctx.moveTo(centerX, centerY);
        ctx.lineTo(canvas.width / 2, canvas.height / 2);
        ctx.stroke();
    });
}

/**
 * Check for new objects and announce them
 * @param {Array} detections - Current detections
 */
function checkForNewObjects(detections) {
    const currentObjects = new Set(detections.map(d => d.class));
    
    // Find new objects
    const newObjects = [...currentObjects].filter(obj => !AppState.lastAnnouncedObjects.has(obj));
    
    if (newObjects.length > 0) {
        // Announce new objects
        const announcement = `New object detected: ${newObjects.join(', ')}`;
        announceToScreenReader(announcement);
        
        // Update last announced set
        AppState.lastAnnouncedObjects = currentObjects;
    }
}

/**
 * Show toast notification
 * @param {string} message - Message to display
 * @param {string} type - Type of toast (info, success, error)
 */
function showToast(message, type = 'info') {
    Elements.toastMessage.textContent = message;
    Elements.toast.className = `toast toast-${type}`;
    Elements.toast.hidden = false;
    
    // Auto-hide after 3 seconds
    setTimeout(() => {
        Elements.toast.hidden = true;
    }, 3000);
}

/**
 * Show loading indicator
 */
function showLoading() {
    Elements.loadingIndicator.hidden = false;
}

/**
 * Hide loading indicator
 */
function hideLoading() {
    Elements.loadingIndicator.hidden = true;
}

/**
 * Announce message to screen readers
 * @param {string} message - Message to announce
 */
function announceToScreenReader(message) {
    const announcement = document.createElement('div');
    announcement.setAttribute('role', 'status');
    announcement.setAttribute('aria-live', 'polite');
    announcement.className = 'sr-only';
    announcement.textContent = message;
    
    document.body.appendChild(announcement);
    
    // Remove after announcement
    setTimeout(() => {
        document.body.removeChild(announcement);
    }, 1000);
}

/**
 * Save settings to localStorage
 */
function saveSettings() {
    localStorage.setItem('visionar-settings', JSON.stringify({
        autoAnnounce: AppState.autoAnnounce,
        highContrast: AppState.settings.highContrast,
        largeText: AppState.settings.largeText,
        confidenceThreshold: AppState.settings.confidenceThreshold
    }));
}

/**
 * Load settings from localStorage
 */
function loadSettings() {
    const saved = localStorage.getItem('visionar-settings');
    if (!saved) return;
    
    try {
        const settings = JSON.parse(saved);
        
        // Apply settings
        if (settings.autoAnnounce) {
            document.getElementById('auto-announce').checked = true;
            AppState.autoAnnounce = true;
        }
        
        if (settings.highContrast) {
            document.getElementById('high-contrast').checked = true;
            document.body.classList.add('high-contrast');
            AppState.settings.highContrast = true;
        }
        
        if (settings.largeText) {
            document.getElementById('large-text').checked = true;
            document.body.classList.add('large-text');
            AppState.settings.largeText = true;
        }
        
        if (settings.confidenceThreshold) {
            const value = Math.round(settings.confidenceThreshold * 100);
            document.getElementById('confidence-threshold').value = value;
            document.getElementById('confidence-value').textContent = `${value}%`;
            AppState.settings.confidenceThreshold = settings.confidenceThreshold;
        }
    } catch (error) {
        console.error('Error loading settings:', error);
    }
}

/**
 * Handle visibility change (pause when tab is hidden)
 */
document.addEventListener('visibilitychange', () => {
    if (document.hidden && AppState.isDetecting) {
        console.log('Tab hidden, detection continues in background');
    }
});

// Export for debugging (optional)
window.VisionAR = {
    AppState,
    startDetection,
    stopDetection,
    speakDetections
};
