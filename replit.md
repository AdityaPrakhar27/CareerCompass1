# AI Career Guidance System

## Overview

This is a Flask-based web application that provides AI-powered career guidance and recommendations. The system collects user profile information, conducts aptitude tests, and leverages OpenAI's GPT models to generate personalized career recommendations and learning paths. The application features a modern dark-themed interface and provides comprehensive career analysis including strengths assessment, areas for improvement, and actionable next steps.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Template Engine**: Jinja2 templates with Flask for server-side rendering
- **UI Framework**: Bootstrap 5 with dark theme for responsive design
- **Icons**: Feather icons for consistent iconography
- **Styling**: Custom CSS with CSS variables for theming and animations
- **JavaScript**: Vanilla JavaScript for form handling, API interactions, and dynamic UI updates
- **Multi-step Interface**: Progressive form with step indicators for user profile collection and aptitude testing

### Backend Architecture
- **Web Framework**: Flask with CORS enabled for cross-origin requests
- **Session Management**: Flask sessions with configurable secret key for user state management
- **Data Storage**: In-memory dictionaries for user profiles and results (no persistent database)
- **API Design**: RESTful endpoints for profile submission and data retrieval
- **Error Handling**: Comprehensive validation and error responses with appropriate HTTP status codes

### AI Integration
- **AI Service**: OpenAI GPT-5 integration for generating career recommendations
- **Prompt Engineering**: Structured prompts for consistent JSON-formatted responses
- **Response Processing**: Parsing AI responses into structured career recommendations, learning paths, and assessments
- **Content Generation**: AI-generated aptitude tests and personalized career analysis

### Application Flow
- **Step 1**: User profile collection (name, age, skills, interests, aspirations, experience)
- **Step 2**: AI-generated aptitude test administration
- **Step 3**: Comprehensive career analysis and recommendations display
- **State Management**: Session-based user tracking and result persistence

## External Dependencies

### Third-Party Services
- **OpenAI API**: GPT-5 model for generating career recommendations and aptitude tests
- **Bootstrap CDN**: UI framework and styling components
- **Feather Icons CDN**: Icon library for consistent UI elements

### Python Libraries
- **Flask**: Web application framework
- **Flask-CORS**: Cross-origin resource sharing support
- **OpenAI**: Official OpenAI Python client library

### Environment Configuration
- **OPENAI_API_KEY**: Required environment variable for OpenAI API access
- **SESSION_SECRET**: Optional environment variable for Flask session security

### Frontend Dependencies
- **Bootstrap 5**: Responsive design framework with dark theme support
- **Feather Icons**: Lightweight icon library
- **Vanilla JavaScript**: No additional frontend frameworks or libraries