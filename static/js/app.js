// AI Career Guidance System - Main JavaScript File

// Global variables
let currentStep = 1;
let globalUserProfile = {};
let globalAptitudeQuestions = [];

// Utility Functions
function showAlert(message, type = 'info', containerId = 'alertContainer') {
    const alertContainer = document.getElementById(containerId);
    if (!alertContainer) return;
    
    const alertId = 'alert-' + Date.now();
    const alertHtml = `
        <div id="${alertId}" class="alert alert-${type} alert-dismissible fade show" role="alert">
            <i data-feather="${getAlertIcon(type)}" class="me-2"></i>
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
        </div>
    `;
    
    alertContainer.innerHTML = alertHtml;
    
    // Re-initialize feather icons for the new alert
    feather.replace();
    
    // Auto-dismiss after 5 seconds for success/info messages
    if (type === 'success' || type === 'info') {
        setTimeout(() => {
            const alertElement = document.getElementById(alertId);
            if (alertElement) {
                const bsAlert = new bootstrap.Alert(alertElement);
                bsAlert.close();
            }
        }, 5000);
    }
}

function getAlertIcon(type) {
    const icons = {
        'success': 'check-circle',
        'danger': 'alert-circle',
        'warning': 'alert-triangle',
        'info': 'info'
    };
    return icons[type] || 'info';
}

function clearAlerts(containerId = 'alertContainer') {
    const alertContainer = document.getElementById(containerId);
    if (alertContainer) {
        alertContainer.innerHTML = '';
    }
}

function validateEmail(email) {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
}

function validateForm(formElement) {
    if (!formElement) return false;
    
    formElement.classList.add('was-validated');
    return formElement.checkValidity();
}

// API Functions
async function makeApiRequest(url, options = {}) {
    try {
        const defaultOptions = {
            headers: {
                'Content-Type': 'application/json',
            },
        };
        
        const response = await fetch(url, { ...defaultOptions, ...options });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const data = await response.json();
        return data;
    } catch (error) {
        console.error('API request failed:', error);
        throw error;
    }
}

// Form Handling Functions
function collectFormData(formElement) {
    const formData = new FormData(formElement);
    const data = {};
    
    for (let [key, value] of formData.entries()) {
        data[key] = value.trim();
    }
    
    return data;
}

function resetForm(formId) {
    const form = document.getElementById(formId);
    if (form) {
        form.reset();
        form.classList.remove('was-validated');
    }
}

// Step Management Functions
function updateStep(stepNumber) {
    currentStep = stepNumber;
    
    // Reset all steps
    document.querySelectorAll('.step-item').forEach(step => {
        step.classList.remove('active', 'completed');
    });
    
    // Mark completed steps
    for (let i = 1; i < stepNumber; i++) {
        const stepElement = document.getElementById(`step${i}`);
        if (stepElement) {
            stepElement.classList.add('completed');
        }
    }
    
    // Mark current step as active
    const currentStepElement = document.getElementById(`step${stepNumber}`);
    if (currentStepElement) {
        currentStepElement.classList.add('active');
    }
}

function showStep(stepId) {
    // Hide all steps
    document.querySelectorAll('[id$="Form"], [id$="Test"], [id$="Card"]').forEach(element => {
        element.classList.add('d-none');
    });
    
    // Show target step
    const targetElement = document.getElementById(stepId);
    if (targetElement) {
        targetElement.classList.remove('d-none');
        targetElement.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
}

// Profile Management Functions
function saveUserProfile(profileData) {
    globalUserProfile = { ...globalUserProfile, ...profileData };
    
    // Save to localStorage as backup
    localStorage.setItem('userProfile', JSON.stringify(globalUserProfile));
}

function loadUserProfile() {
    const saved = localStorage.getItem('userProfile');
    if (saved) {
        try {
            globalUserProfile = JSON.parse(saved);
            return globalUserProfile;
        } catch (error) {
            console.error('Error loading saved profile:', error);
        }
    }
    return {};
}

function clearUserProfile() {
    globalUserProfile = {};
    localStorage.removeItem('userProfile');
}

// Aptitude Test Functions
function renderAptitudeQuestion(question, index) {
    return `
        <div class="question-container mb-4 fade-in" data-question-id="${question.id}">
            <div class="card bg-secondary border-0">
                <div class="card-body">
                    <div class="d-flex justify-content-between align-items-start mb-3">
                        <h6 class="fw-bold mb-0">Question ${index + 1}</h6>
                        <span class="badge bg-primary">${question.category || 'General'}</span>
                    </div>
                    <p class="mb-3">${question.question}</p>
                    <div class="row">
                        ${question.options.map((option, optionIndex) => `
                            <div class="col-md-6 mb-2">
                                <div class="form-check">
                                    <input class="form-check-input" type="radio" 
                                           name="question_${question.id}" value="${optionIndex}" 
                                           id="q${question.id}_${optionIndex}" required>
                                    <label class="form-check-label" for="q${question.id}_${optionIndex}">
                                        ${option}
                                    </label>
                                </div>
                            </div>
                        `).join('')}
                    </div>
                    <div class="invalid-feedback">
                        Please select an answer for this question.
                    </div>
                </div>
            </div>
        </div>
    `;
}

function collectAptitudeAnswers() {
    const answers = [];
    
    globalAptitudeQuestions.forEach(question => {
        const selectedOption = document.querySelector(`input[name="question_${question.id}"]:checked`);
        if (selectedOption) {
            answers.push({
                question_id: question.id,
                question: question.question,
                answer: question.options[selectedOption.value],
                answer_index: parseInt(selectedOption.value),
                category: question.category || 'General'
            });
        }
    });
    
    return answers;
}

function validateAptitudeTest() {
    let isValid = true;
    const unansweredQuestions = [];
    
    globalAptitudeQuestions.forEach((question, index) => {
        const selectedOption = document.querySelector(`input[name="question_${question.id}"]:checked`);
        if (!selectedOption) {
            isValid = false;
            unansweredQuestions.push(index + 1);
        }
    });
    
    if (!isValid) {
        showAlert(
            `Please answer all questions. Missing answers for question(s): ${unansweredQuestions.join(', ')}`,
            'warning'
        );
    }
    
    return isValid;
}

// Results Display Functions
function createProgressBar(percentage, label, color = 'primary') {
    return `
        <div class="mb-3">
            <div class="d-flex justify-content-between mb-1">
                <span class="small">${label}</span>
                <span class="small fw-bold">${percentage}%</span>
            </div>
            <div class="progress" style="height: 8px;">
                <div class="progress-bar bg-${color}" role="progressbar" 
                     style="width: ${percentage}%"></div>
            </div>
        </div>
    `;
}

function formatSalaryRange(range) {
    if (!range) return 'Not specified';
    return range.replace(/(\$\d+),(\d+)/g, '$1,$2');
}

function getPriorityBadgeClass(priority) {
    const classes = {
        'High': 'bg-danger',
        'Medium': 'bg-warning',
        'Low': 'bg-info'
    };
    return classes[priority] || 'bg-secondary';
}

// Event Listeners
document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
    
    // Initialize popovers
    const popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    popoverTriggerList.map(function (popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });
    
    // Load saved profile if available
    loadUserProfile();
    
    // Initialize Feather icons
    if (typeof feather !== 'undefined') {
        feather.replace();
    }
});

// Smooth scrolling for anchor links
document.addEventListener('click', function(e) {
    if (e.target.matches('a[href^="#"]')) {
        e.preventDefault();
        const targetId = e.target.getAttribute('href').substring(1);
        const targetElement = document.getElementById(targetId);
        
        if (targetElement) {
            targetElement.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    }
});

// Handle browser back/forward navigation
window.addEventListener('popstate', function(e) {
    if (e.state && e.state.step) {
        updateStep(e.state.step);
    }
});

// Export functions for global use
window.CareerGuidance = {
    showAlert,
    clearAlerts,
    validateForm,
    updateStep,
    saveUserProfile,
    loadUserProfile,
    clearUserProfile,
    collectAptitudeAnswers,
    validateAptitudeTest,
    makeApiRequest,
    createProgressBar,
    formatSalaryRange,
    getPriorityBadgeClass
};

// Console welcome message
console.log('%c🎯 AI Career Guidance System', 'color: #0d6efd; font-size: 18px; font-weight: bold;');
console.log('%cSystem initialized successfully!', 'color: #198754; font-size: 14px;');
