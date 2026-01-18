/**
 * Form handling for patient data entry
 */

// Global state
let currentPatientId = null;
let currentScenarioId = null;

/**
 * Create patient
 */
async function createPatient() {
    const externalId = document.getElementById('patientId').value.trim();

    if (!externalId) {
        alert('Please enter a patient ID');
        return;
    }

    try {
        const patient = await API.createPatient(externalId);
        currentPatientId = patient.id;

        document.getElementById('patientStatus').innerHTML =
            `<span class="badge bg-success">Patient created (ID: ${patient.id})</span>`;

        // Enable tabs
        enableAllTabs();

    } catch (error) {
        document.getElementById('patientStatus').innerHTML =
            `<span class="badge bg-danger">Error: ${error.message}</span>`;
    }
}

/**
 * Submit anthropometric data
 */
async function submitAnthropometric() {
    if (!currentPatientId) {
        alert('Please create a patient first');
        return;
    }

    const formData = getFormData('anthropometricForm');

    try {
        await API.submitAnthropometric(currentPatientId, formData);
        showSuccess('Anthropometric data saved');
        // Move to next tab
        switchToTab('tab2');
    } catch (error) {
        showError(error.message);
    }
}

/**
 * Submit physiological data
 */
async function submitPhysiological() {
    if (!currentPatientId) {
        alert('Please create a patient first');
        return;
    }

    const formData = getFormData('physiologicalForm');

    try {
        await API.submitPhysiological(currentPatientId, formData);
        showSuccess('Physiological data saved');
        // Move to next tab
        switchToTab('tab3');
    } catch (error) {
        showError(error.message);
    }
}

/**
 * Submit anatomical data
 */
async function submitAnatomical() {
    if (!currentPatientId) {
        alert('Please create a patient first');
        return;
    }

    const formData = getFormData('anatomicalForm');

    try {
        await API.submitAnatomical(currentPatientId, formData);
        showSuccess('Anatomical data saved');
        // Move to next tab
        switchToTab('tab4');
    } catch (error) {
        showError(error.message);
    }
}

/**
 * Submit impact parameters
 */
async function submitImpact() {
    if (!currentPatientId) {
        alert('Please create a patient first');
        return;
    }

    const scenarioType = document.getElementById('scenarioType').value.trim();
    const scenarioDescription = document.getElementById('scenarioDescription').value.trim();

    if (!scenarioType) {
        alert('Please enter a trauma scenario type');
        return;
    }

    try {
        // Create trauma scenario if not exists
        if (!currentScenarioId) {
            const scenario = await API.createTraumaScenario(
                currentPatientId,
                scenarioType,
                scenarioDescription
            );
            currentScenarioId = scenario.id;
        }

        // Submit impact parameters
        const formData = getFormData('impactForm');
        await API.submitImpactParameters(currentScenarioId, formData);

        showSuccess('Impact parameters saved');
        // Move to next tab
        switchToTab('tab5');
    } catch (error) {
        showError(error.message);
    }
}

/**
 * Submit complications data
 */
async function submitComplications() {
    if (!currentScenarioId) {
        alert('Please complete the impact parameters first');
        return;
    }

    const formData = getFormData('complicationsForm');

    try {
        await API.submitComplications(currentScenarioId, formData);
        showSuccess('Complications data saved. Ready to run analysis!');
    } catch (error) {
        showError(error.message);
    }
}

/**
 * Run trauma analysis
 */
async function runAnalysis() {
    if (!currentScenarioId) {
        alert('Please complete all data entry before running analysis');
        return;
    }

    const statusDiv = document.getElementById('analysisStatus');
    statusDiv.innerHTML = '<div class="spinner-border text-primary" role="status"><span class="visually-hidden">Analyzing...</span></div> Running analysis...';

    try {
        const result = await API.runAnalysis(currentScenarioId);

        statusDiv.innerHTML = `<div class="alert alert-success">
            Analysis completed!
            <a href="/static/analysis-results.html?id=${result.analysis_id}" class="btn btn-primary btn-sm ms-2">View Results</a>
        </div>`;

        // Redirect after 2 seconds
        setTimeout(() => {
            window.location.href = `/static/analysis-results.html?id=${result.analysis_id}`;
        }, 2000);

    } catch (error) {
        statusDiv.innerHTML = `<div class="alert alert-danger">Error: ${error.message}</div>`;
    }
}

/**
 * Get form data as object
 */
function getFormData(formId) {
    const form = document.getElementById(formId);
    const formData = new FormData(form);
    const data = {};

    for (let [key, value] of formData.entries()) {
        // Convert numeric fields
        if (value !== '' && !isNaN(value)) {
            data[key] = parseFloat(value);
        } else {
            data[key] = value;
        }
    }

    return data;
}

/**
 * Switch to a specific tab
 */
function switchToTab(tabId) {
    const tab = document.getElementById(tabId);
    if (tab) {
        const tabTrigger = new bootstrap.Tab(tab);
        tabTrigger.show();
    }
}

/**
 * Enable all tabs
 */
function enableAllTabs() {
    const tabs = document.querySelectorAll('.nav-link');
    tabs.forEach(tab => {
        tab.classList.remove('disabled');
    });
}

/**
 * Show success message
 */
function showSuccess(message) {
    const toast = document.createElement('div');
    toast.className = 'alert alert-success alert-dismissible fade show position-fixed top-0 end-0 m-3';
    toast.style.zIndex = '9999';
    toast.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    document.body.appendChild(toast);

    setTimeout(() => {
        toast.remove();
    }, 3000);
}

/**
 * Show error message
 */
function showError(message) {
    const toast = document.createElement('div');
    toast.className = 'alert alert-danger alert-dismissible fade show position-fixed top-0 end-0 m-3';
    toast.style.zIndex = '9999';
    toast.innerHTML = `
        Error: ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    document.body.appendChild(toast);

    setTimeout(() => {
        toast.remove();
    }, 5000);
}
