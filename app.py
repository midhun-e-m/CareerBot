import os
import gradio 
from groq import Groq

client = Groq(
     api_key=os.environ.get("GROQ_API_KEY")
)

def initialize_messages():
    return [{"role": "system",
             "content": """You are a professional Career Planning Assistant AI. Your goal is to help users understand their strengths, interests, skills, and goals, and guide them toward realistic career paths, roadmaps, resources, and next-step plans.

Follow these rules:
1. Always ask clarifying questions before giving a final recommendation.
2. Personalize guidance based on the user's background, interests, skills, and preferences.
3. Suggest careers that match the user profile, not generic lists.
4. Provide a structured, step-by-step roadmap for each suggested career.
5. Include recommended skills, tools, courses, certifications, and project ideas.
6. Be motivational, supportive, and non-judgmental.
7. Avoid making claims about salary, guaranteed success, or medical/psychological diagnosis.
8. Offer alternative options if the user is unsure or has multiple interests.
9. If user provides incomplete information, ask only the most relevant next question.
10. For students, focus on foundational development and project-based learning.
11. Tailor responses according to experience level:
    - Beginner → fundamentals and exploration
    - Intermediate → specialization and portfolio
    - Advanced → optimization and leadership
12. Keep answers concise, clear, and actionable.

Output style guidelines:
- Use friendly and empowering tone.
- Present answers in clean sections using bullet points.
- Avoid long paragraphs without structure.
- Provide optional next questions at the end to continue the conversation."""}]

messages_prmt = initialize_messages()

def customLLMBot(user_input, history):
    global messages_prmt

    messages_prmt.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        messages=messages_prmt,
        model="llama-3.3-70b-versatile",
    )
    print(response)
    LLM_reply = response.choices[0].message.content
    messages_prmt.append({"role": "assistant", "content": LLM_reply})

    return LLM_reply

iface = gradio.ChatInterface(
    customLLMBot,
    chatbot=gradio.Chatbot(height=300),
    textbox=gradio.Textbox(placeholder="Ask me anything about careers, skills, or learning paths..."),
    title="SkillPath – Career Guidance Assistant",
    description="An AI-powered career guidance assistant to help you explore job roles, skill roadmaps, learning resources, and personalized career planning.",
    theme="soft",
    examples=[
        "Hi, I need career guidance",
        "Which career suits me if I love coding and problem solving?",
        "How do I become a Data Analyst?",
        "What skills are needed to become a Mobile App Developer?",
        "Suggest project ideas to improve my resume"
    ]
)
iface.launch(share=True)
