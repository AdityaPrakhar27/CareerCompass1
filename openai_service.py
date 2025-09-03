import json
import os

# Check which AI service to use based on available API keys
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")

if GEMINI_API_KEY:
    # Use Gemini API (free tier available)
    from google import genai
    from google.genai import types
    client = genai.Client(api_key=GEMINI_API_KEY)
    AI_SERVICE = "GEMINI"
elif OPENAI_API_KEY:
    # Use OpenAI API
    from openai import OpenAI
    openai = OpenAI(api_key=OPENAI_API_KEY)
    AI_SERVICE = "OPENAI"
else:
    AI_SERVICE = None

def generate_career_recommendations(user_profile):
    """Generate personalized career recommendations using AI (Gemini or OpenAI)"""
    try:
        if AI_SERVICE is None:
            return {
                "error": "No AI service configured. Please add either GEMINI_API_KEY or OPENAI_API_KEY to your environment variables.",
                "career_recommendations": [],
                "learning_paths": [],
                "strengths": [],
                "areas_for_improvement": [],
                "next_steps": []
            }

        prompt = f"""
        Based on the following user profile, provide personalized career recommendations and learning paths.
        
        User Profile:
        - Name: {user_profile['name']}
        - Age: {user_profile['age']}
        - Skills: {user_profile['skills']}
        - Interests: {user_profile['interests']}
        - Career Aspirations: {user_profile['aspirations']}
        - Past Experience: {user_profile['experience']}
        - Aptitude Test Answers: {user_profile.get('aptitude_answers', [])}
        
        Please provide a comprehensive career analysis in JSON format with the following structure:
        {{
            "career_recommendations": [
                {{
                    "title": "Career Title",
                    "description": "Brief description of the career",
                    "match_percentage": 85,
                    "required_skills": ["skill1", "skill2"],
                    "salary_range": "$50,000 - $80,000",
                    "growth_prospects": "High/Medium/Low"
                }}
            ],
            "learning_paths": [
                {{
                    "title": "Learning Path Title",
                    "description": "Description of learning path",
                    "duration": "6-12 months",
                    "resources": ["resource1", "resource2"],
                    "priority": "High/Medium/Low"
                }}
            ],
            "strengths": ["strength1", "strength2"],
            "areas_for_improvement": ["area1", "area2"],
            "next_steps": ["step1", "step2"]
        }}
        
        Provide at least 3 career recommendations and 3 learning paths. Be specific and actionable.
        """

        if AI_SERVICE == "GEMINI":
            # Use Gemini API
            system_prompt = "You are an expert career counselor with deep knowledge of various industries, job markets, and career development. Provide detailed, personalized, and actionable career guidance. Always respond with valid JSON format."
            
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=[
                    types.Content(role="user", parts=[types.Part(text=f"{system_prompt}\n\n{prompt}")])
                ],
                config=types.GenerateContentConfig(
                    response_mime_type="application/json"
                )
            )
            
            result = json.loads(response.text)
            return result
            
        elif AI_SERVICE == "OPENAI":
            # Use OpenAI API
            response = openai.chat.completions.create(
                model="gpt-5",
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert career counselor with deep knowledge of various industries, job markets, and career development. Provide detailed, personalized, and actionable career guidance."
                    },
                    {"role": "user", "content": prompt}
                ],
                response_format={"type": "json_object"},
                max_tokens=2000
            )
            
            result = json.loads(response.choices[0].message.content)
            return result
        
    except Exception as e:
        print(f"Error generating career recommendations: {e}")
        error_message = str(e)
        if "429" in error_message or "quota" in error_message.lower():
            return {
                "error": "OpenAI API quota exceeded. Please check your OpenAI account billing and add credits to continue using the AI features.",
                "career_recommendations": [],
                "learning_paths": [],
                "strengths": [],
                "areas_for_improvement": [],
                "next_steps": []
            }
        return {
            "error": f"Failed to generate career recommendations: {error_message}",
            "career_recommendations": [],
            "learning_paths": [],
            "strengths": [],
            "areas_for_improvement": [],
            "next_steps": []
        }

def generate_aptitude_test(interests, skills):
    """Generate aptitude test questions based on user interests and skills"""
    try:
        if AI_SERVICE is None:
            return [
                {
                    "id": 1,
                    "question": "⚠️ No AI service configured. How do you prefer to work on complex problems?",
                    "options": ["Break them into smaller parts", "Tackle them head-on", "Collaborate with others", "Research thoroughly first"],
                    "category": "problem_solving"
                }
            ]

        prompt = f"""
        Create an aptitude test with 10 multiple-choice questions to assess career suitability.
        Focus on the user's interests: {interests} and skills: {skills}
        
        Generate questions that test:
        - Problem-solving abilities
        - Communication preferences
        - Work environment preferences
        - Leadership style
        - Learning preferences
        - Decision-making approach
        
        Return the questions in JSON format:
        {{
            "questions": [
                {{
                    "id": 1,
                    "question": "Question text here?",
                    "options": ["Option A", "Option B", "Option C", "Option D"],
                    "category": "problem_solving"
                }}
            ]
        }}
        
        Make questions relevant to career assessment and personality traits that influence career success.
        """

        if AI_SERVICE == "GEMINI":
            # Use Gemini API
            system_prompt = "You are an expert in psychometric testing and career assessment. Create meaningful aptitude test questions that help identify suitable career paths. Always respond with valid JSON format."
            
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=[
                    types.Content(role="user", parts=[types.Part(text=f"{system_prompt}\n\n{prompt}")])
                ],
                config=types.GenerateContentConfig(
                    response_mime_type="application/json"
                )
            )
            
            result = json.loads(response.text)
            return result.get("questions", [])
            
        elif AI_SERVICE == "OPENAI":
            # Use OpenAI API
            response = openai.chat.completions.create(
                model="gpt-5",
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert in psychometric testing and career assessment. Create meaningful aptitude test questions that help identify suitable career paths."
                    },
                    {"role": "user", "content": prompt}
                ],
                response_format={"type": "json_object"},
                max_tokens=1500
            )
            
            result = json.loads(response.choices[0].message.content)
            return result.get("questions", [])
        
    except Exception as e:
        print(f"Error generating aptitude test: {e}")
        error_message = str(e)
        if "429" in error_message or "quota" in error_message.lower():
            # Return default questions with quota error message
            return [
                {
                    "id": 1,
                    "question": "⚠️ OpenAI quota exceeded. Using basic questions. How do you prefer to work on complex problems?",
                    "options": ["Break them into smaller parts", "Tackle them head-on", "Collaborate with others", "Research thoroughly first"],
                    "category": "problem_solving"
                },
                {
                    "id": 2,
                    "question": "What type of work environment motivates you most?",
                    "options": ["Fast-paced and dynamic", "Quiet and focused", "Collaborative and social", "Structured and organized"],
                    "category": "work_environment"
                }
            ]
        # Return default questions if OpenAI fails
        return [
            {
                "id": 1,
                "question": "How do you prefer to work on complex problems?",
                "options": ["Break them into smaller parts", "Tackle them head-on", "Collaborate with others", "Research thoroughly first"],
                "category": "problem_solving"
            },
            {
                "id": 2,
                "question": "What type of work environment motivates you most?",
                "options": ["Fast-paced and dynamic", "Quiet and focused", "Collaborative and social", "Structured and organized"],
                "category": "work_environment"
            }
        ]
