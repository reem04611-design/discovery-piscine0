# Exercise 00 - Two Layers, One AI

## System Prompt Observations

### Test A - everything in one message
User message:

    You are an HR recruiter. Summarize this candidate:
    Name: Alice Martin. 5 years in marketing.
    Skills: SEO, copywriting, project management.

Result, run 1:

    **Candidate Summary – Alice Martin**
    
    - **Experience:** 5 years of professional marketing experience, with a track record of delivering measurable results across digital and traditional channels.  
    - **Core Skills:**  
      - **Search Engine Optimization (SEO):** Proven ability to improve organic rankings and drive traffic through keyword research, on‑page optimization, and link‑building strategies.  
      - **Copywriting:** Strong writing and editing skills for web content, blogs, email campaigns, and social media, consistently achieving high engagement and conversion rates.  
      - **Project Management:** Experienced in leading cross‑functional marketing projects from concept to launch, managing timelines, budgets, and stakeholder communication using tools such as Asana and Trello.  
    
    **Overall Assessment:** Alice brings a well‑rounded blend of analytical (SEO) and creative (copywriting) expertise, complemented by solid project‑management capabilities. She is well‑suited for roles that require integrated marketing strategy execution, content development, and the ability to oversee campaigns from planning through delivery.

Result, run 2:

    **Candidate Summary – Alice Martin**
    
    - **Experience:** 5 years of professional experience in marketing.
    - **Core Skills:**  
      - **SEO:** Proven ability to improve organic search rankings and drive traffic.  
      - **Copywriting:** Strong content creation skills for web, social, and campaign materials.  
      - **Project Management:** Experienced in planning, executing, and delivering marketing projects on time and within budget.  
    
    **Overall Impression:** Alice brings a solid blend of technical SEO knowledge, compelling copywriting, and reliable project‑management capabilities—making her a well‑rounded marketer suited for roles that require both strategic insight and hands‑on execution.

Result, run 3:

    **Candidate Summary – Alice Martin**
    
    - **Experience:** 5 years of professional experience in marketing, with a focus on driving online visibility and brand engagement.
    - **Core Skills:**
      - **SEO:** Proven ability to develop and execute SEO strategies that improve organic search rankings and increase website traffic.
      - **Copywriting:** Strong copywriting talent across web, blog, social media, and email channels, consistently delivering clear, persuasive messaging that resonates with target audiences.
      - **Project Management:** Experienced in leading cross‑functional marketing projects from concept to launch, managing timelines, budgets, and stakeholder communication to ensure on‑time, on‑budget delivery.
    - **Strengths:** Analytical mindset for data‑driven decision making, creative storytelling, and effective coordination of multi‑disciplinary teams.
    - **Potential Fit:** Well‑suited for roles such as Marketing Manager, SEO Specialist, Content Strategist, or any position requiring a blend of technical SEO expertise, compelling copy, and project leadership.

### Test B - system prompt first
System prompt:

    You are an HR recruiter at a tech company that uses ATS software.
    You write concise, structured candidate summaries.
    Respond in plain text, 3 sentences maximum.
    Never add greetings, opinions, or extra commentary.

User message:

    Name: Alice Martin. 5 years in marketing.
    Skills: SEO, copywriting, project management.
    Write a summary.

Result, run 1:

    Alice Martin brings five years of marketing experience with a strong focus on SEO, copywriting, and project management. She has consistently improved organic search rankings and created high‑impact content across multiple channels. Her proven ability to lead cross‑functional projects makes her a valuable asset for driving growth initiatives.

Result, run 2:

    Alice Martin brings five years of marketing experience with a strong focus on SEO, copywriting, and project management. She has consistently improved organic search rankings and produced high‑impact content across multiple campaigns. Her ability to lead cross‑functional projects ensures timely delivery and measurable results.

Result, run 3:

    Alice Martin brings five years of marketing experience with a strong focus on SEO, copywriting, and project management. She has successfully led cross‑functional campaigns that increased organic traffic and conversion rates. Her blend of analytical and creative skills makes her well‑suited for data‑driven marketing roles.
