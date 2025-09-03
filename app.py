import os
import logging
from flask import Flask, render_template, request, jsonify, session
from flask_cors import CORS
from openai_service import generate_career_recommendations, generate_aptitude_test

# Set up logging
logging.basicConfig(level=logging.DEBUG)

# Create Flask app
app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "default_secret_key_for_development")

# Enable CORS for cross-origin requests
CORS(app)

# In-memory storage for user data and results
user_profiles = {}
user_results = {}
aptitude_questions = []

@app.route('/')
def home():
    """Home page with system introduction"""
    return render_template('index.html')

@app.route('/form')
def form():
    """Form page to collect user details and conduct aptitude test"""
    return render_template('form.html')

@app.route('/results')
def results():
    """Results page showing career recommendations"""
    return render_template('results.html')

@app.route('/api/submit_profile', methods=['POST'])
def submit_profile():
    """API endpoint to submit user profile and get career recommendations"""
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['name', 'age', 'skills', 'interests', 'aspirations', 'experience']
        for field in required_fields:
            if not data.get(field):
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        # Generate unique user ID
        user_id = len(user_profiles) + 1
        
        # Store user profile
        user_profiles[user_id] = {
            'name': data['name'],
            'age': int(data['age']),
            'skills': data['skills'],
            'interests': data['interests'],
            'aspirations': data['aspirations'],
            'experience': data['experience'],
            'aptitude_answers': data.get('aptitude_answers', [])
        }
        
        # Generate career recommendations using OpenAI
        recommendations = generate_career_recommendations(user_profiles[user_id])
        
        # Store results
        user_results[user_id] = recommendations
        
        # Store user_id in session for results page
        session['user_id'] = user_id
        
        return jsonify({
            'success': True,
            'user_id': user_id,
            'message': 'Profile submitted successfully'
        })
        
    except Exception as e:
        logging.error(f"Error submitting profile: {str(e)}")
        return jsonify({'error': 'Internal server error occurred'}), 500

@app.route('/api/get_results')
def get_results():
    """API endpoint to get career recommendations for the current user"""
    try:
        user_id = session.get('user_id')
        if not user_id:
            return jsonify({'error': 'No user session found'}), 404
        
        if user_id not in user_results:
            return jsonify({'error': 'No results found for user'}), 404
        
        profile = user_profiles.get(user_id, {})
        results = user_results[user_id]
        
        return jsonify({
            'success': True,
            'profile': profile,
            'results': results
        })
        
    except Exception as e:
        logging.error(f"Error getting results: {str(e)}")
        return jsonify({'error': 'Internal server error occurred'}), 500

@app.route('/api/generate_aptitude_test', methods=['POST'])
def get_aptitude_test():
    """API endpoint to generate aptitude test questions"""
    try:
        data = request.get_json()
        interests = data.get('interests', '')
        skills = data.get('skills', '')
        
        # Generate aptitude test questions using OpenAI
        questions = generate_aptitude_test(interests, skills)
        
        return jsonify({
            'success': True,
            'questions': questions
        })
        
    except Exception as e:
        logging.error(f"Error generating aptitude test: {str(e)}")
        return jsonify({'error': 'Failed to generate aptitude test'}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
