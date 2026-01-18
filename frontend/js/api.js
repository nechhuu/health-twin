/**
 * API client for Trauma Digital Twin
 */

const API_BASE = '/api/v1';

const API = {
    /**
     * Create a new patient
     */
    async createPatient(externalId) {
        const response = await fetch(`${API_BASE}/patients/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ external_id: externalId })
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || 'Failed to create patient');
        }

        return await response.json();
    },

    /**
     * Get patient by ID
     */
    async getPatient(patientId) {
        const response = await fetch(`${API_BASE}/patients/${patientId}`);

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || 'Failed to get patient');
        }

        return await response.json();
    },

    /**
     * Submit anthropometric measurements
     */
    async submitAnthropometric(patientId, data) {
        const response = await fetch(`${API_BASE}/measurements/anthropometric/${patientId}`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || 'Failed to submit anthropometric data');
        }

        return await response.json();
    },

    /**
     * Submit physiological measurements
     */
    async submitPhysiological(patientId, data) {
        const response = await fetch(`${API_BASE}/measurements/physiological/${patientId}`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || 'Failed to submit physiological data');
        }

        return await response.json();
    },

    /**
     * Submit anatomical measurements
     */
    async submitAnatomical(patientId, data) {
        const response = await fetch(`${API_BASE}/measurements/anatomical/${patientId}`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || 'Failed to submit anatomical data');
        }

        return await response.json();
    },

    /**
     * Create trauma scenario
     */
    async createTraumaScenario(patientId, scenarioType, description) {
        const response = await fetch(`${API_BASE}/trauma/scenario`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                patient_id: patientId,
                scenario_type: scenarioType,
                description: description
            })
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || 'Failed to create trauma scenario');
        }

        return await response.json();
    },

    /**
     * Submit impact parameters
     */
    async submitImpactParameters(scenarioId, data) {
        const response = await fetch(`${API_BASE}/trauma/impact-parameters/${scenarioId}`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || 'Failed to submit impact parameters');
        }

        return await response.json();
    },

    /**
     * Submit complications data
     */
    async submitComplications(scenarioId, data) {
        const response = await fetch(`${API_BASE}/trauma/complications/${scenarioId}`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || 'Failed to submit complications data');
        }

        return await response.json();
    },

    /**
     * Run trauma analysis
     */
    async runAnalysis(scenarioId) {
        const response = await fetch(`${API_BASE}/trauma/analyze`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ trauma_scenario_id: scenarioId })
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || 'Failed to run analysis');
        }

        return await response.json();
    },

    /**
     * Get analysis results
     */
    async getAnalysisResults(analysisId) {
        const response = await fetch(`${API_BASE}/trauma/results/${analysisId}`);

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || 'Failed to get analysis results');
        }

        return await response.json();
    }
};
