from django.shortcuts import render, redirect
from .models import Topic, Idea
import ollama

def brainstorming_dashboard(request):
    if request.method == 'POST':
        title = request.POST.get('topic_title')
        
        if title:
            # 1. Save the main topic
            new_topic = Topic.objects.create(title=title)
            
            # 2. Ask Ollama to generate exactly 15 brainstorming points
            prompt = f"Provide exactly 15 highly creative, brief brainstorming ideas or execution angles for the topic: '{title}'. Format them as a numbered list from 1 to 15."
            
            try:
                response = ollama.chat(model='llama3.2', messages=[
                    {'role': 'user', 'content': prompt},
                ])
                ai_response = response['message']['content']
            except Exception as e:
                ai_response = f"Could not reach Ollama: {str(e)}"
            
            # 3. Save the response
            Idea.objects.create(topic=new_topic, text=ai_response)
            
            return redirect('dashboard')

    all_topics = Topic.objects.all().order_by('-created_at')
    return render(request, 'pages/dashboard.html', {'topics': all_topics})