import openai
import os

def build_content(topic, api_key):
    openai.api_key = api_key
    platforms = {
        'Twitter': 'Short, punchy, 280 chars, hashtags.',
        'LinkedIn': 'Professional, detailed, bullet points, corporate tone.',
        'Instagram': 'Casual, emoji-rich, call to action, 5 hashtags.'
    }
    
    content_package = {}
    for platform, requirements in platforms.items():
        prompt = f"Transform this topic into a {platform} post. Requirements: {requirements}. Topic: {topic}"
        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "system", "content": "You are a social media expert."},
                   {"role": "user", "content": prompt}]
        )
        content_package[platform] = response.choices[0].message.content
    
    return content_package

# Usage
# print(build_content("The impact of LLMs on DevOps", "your-api-key"))