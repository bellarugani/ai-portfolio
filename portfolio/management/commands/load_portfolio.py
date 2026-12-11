"""
Fills the database with your projects, skills, and resume.

Run it with:   python manage.py load_portfolio

It is safe to run again. Anything already in the database is left
alone, so edits you make in /admin are never overwritten.

To replace everything with the text in this file, run:
    python manage.py load_portfolio --update
That also removes projects, skills, and resume entries that are
no longer listed here.
"""

from django.core.management.base import BaseCommand

from portfolio.models import Experience, Project, Skill

PROJECTS = [
    {
        "slug": "multi-agent-handyman-workflow",
        "title": "Multi Agent Handyman Workflow",
        "summary": "An n8n system where four AI agents turn a new customer request into a priced estimate, appointment options, and an email.",
        "category": "Business Process Automation",
        "business_problem": (
            "Small service businesses like a handyman company handle every request by hand: reading the request, "
            "working out a price, finding appointment times, and writing back to the customer. It eats up time and "
            "leads to inconsistent pricing and slow replies.\n\n"
            "This project automates that entire process, from the moment a customer request lands in a spreadsheet "
            "to the moment the customer gets an estimate in their inbox."
        ),
        "tools_used": "n8n, AI Agents, OpenAI Chat Model, Google Sheets, Structured Output Parser, Gmail, Prompt engineering, Docker",
        "key_features": (
            "Google Sheets Trigger that starts the workflow automatically whenever a new customer request is added\n"
            "Sort and Limit steps so the workflow handles the newest request\n"
            "Intake Agent that organizes the request into clean, structured data using a Structured Output Parser\n"
            "Pricing Agent that looks up the real numbers in Google Sheets: the service price, the travel fee by ZIP code ($0 for 76706, $10 for 76708, $20 for any other), and the urgency fee (20% for rush jobs)\n"
            "Scheduling Agent that proposes three appointment windows that match the customer's preferences\n"
            "Communications Agent that combines everything into one professional customer email\n"
            "Gmail step that sends the final estimate to the customer"
        ),
        "role": (
            "This was my individual midterm project. I designed and built the whole workflow, wrote the instructions "
            "for each agent, connected the pricing lookup sheets I was given, set up the Google Sheets and Gmail connections, and "
            "connected the data so information from early stages was still available to later agents.\n\n"
            "I tested every combination of ZIP code and urgency, then recorded a demonstration explaining how the "
            "workflow, the business logic, and the AI pieces fit together."
        ),
        "challenges": (
            "The hardest part was keeping customer information available across the whole workflow. Each agent "
            "mainly sees the output of the step right before it, so later agents could lose details like the "
            "customer's scheduling preferences. I made sure each agent could reach back to the Intake Agent's "
            "organized data.\n\n"
            "Pricing also needed care. Instead of letting the AI guess prices, I gave the Pricing Agent lookup tools "
            "connected to Google Sheets so every number comes from real data, and made sure the rush fee and travel "
            "fee were applied correctly and explained clearly to the customer."
        ),
        "lessons_learned": (
            "I learned that splitting a big task into focused agents, each with one job, makes the system easier to "
            "test and fix. I also learned that AI is great at language but should not be trusted to make up numbers. "
            "Giving the agent tools to look up real prices made the estimates accurate and consistent."
        ),
        "image": "portfolio/img/n8n_workflow.png",
        "image_caption": "My actual Handyman workflow in n8n: a Google Sheets trigger, four AI agents, pricing lookup tools, and Gmail.",
        "extra_image": "",
        "extra_image_caption": "",
        "video": "",
        "order": 1,
        "featured": False,
    },
    {
        "slug": "langchain-job-search-assistant",
        "title": "LangChain Job Search Agent",
        "summary": "A multi agent Python app built with LangChain that finds jobs, tracks them without duplicates, and emails a summary.",
        "category": "Multi Agent Systems",
        "business_problem": (
            "Job searching is repetitive. You search several boards, copy listings into a spreadsheet, and lose "
            "track of what you already saw. It is slow, and it is easy to save the same job twice.\n\n"
            "The goal: describe the job you want once, and get a ranked list of fresh openings, a clean tracker "
            "with no duplicates, and a summary email."
        ),
        "tools_used": "Python, LangChain, Claude API, Adzuna API, Google Sheets API, Gmail, pytest, VS Code, Claude Code",
        "key_features": (
            "Intake agent that chats like a recruiter and only asks about details still missing from your profile\n"
            "Job search agent that searches Adzuna, removes listings older than 30 days, filters out deal breakers, and ranks the top 10\n"
            "Documentation agent that logs jobs to a Google Sheet and never adds the same job twice\n"
            "Messaging agent that emails a summary and marks which jobs are new\n"
            "A shared state, like a whiteboard, that all four agents read from and write to\n"
            "Data checks on every piece of information passed between agents\n"
            "Mock mode that runs the whole system with sample data, a local CSV, and a saved email preview, with no API keys\n"
            "Automated tests for the no duplicates logic"
        ),
        "role": (
            "I built this project in VS Code with Claude Code as my coding assistant, following along with a class "
            "assignment. I set up the project, connected the APIs (Claude, Adzuna, Google Sheets, and Gmail), built "
            "each of the four agents, and tested the full pipeline end to end.\n\n"
            "I also ran it in mock mode so the whole system could be demoed without API keys."
        ),
        "challenges": (
            "The biggest challenge was getting the four agents to work together. Each agent depends on the one "
            "before it, so if one passed along data in the wrong shape, everything after it broke.\n\n"
            "Setting up Google Sheets access through a Google Cloud service account was also tricky, which is part "
            "of why mock mode was so useful, so the project can always be demoed."
        ),
        "lessons_learned": (
            "I learned how professional AI apps are structured: shared state, data contracts, configuration in "
            "environment variables, and tests. I also learned that building a mock version first makes "
            "development faster and cheaper."
        ),
        "image": "portfolio/img/langchain_run.png",
        "image_caption": "A real run in mock mode: the agents build my profile, filter 25 listings down to the top 10, log them, and send the summary email.",
        "extra_image": "portfolio/img/langchain_jobsearch.png",
        "extra_image_caption": "How the four agents pass work along the pipeline.",
        "video": "",
        "order": 2,
        "featured": False,
    },
    {
        "slug": "ai-movie-trailer",
        "title": "Dead Air: AI Movie Trailer",
        "summary": "A suspense movie trailer about a late night podcast gone wrong, created with AI video generation in Kling AI.",
        "category": "Generative AI and Media",
        "business_problem": (
            "Producing a movie trailer the traditional way takes actors, sets, lighting, cameras, and an editing "
            "team. For a small studio or marketing team, that cost makes it hard to test a story idea before "
            "investing in it.\n\n"
            "Our challenge was to see how far generative AI could take a story concept, turning it into a "
            "finished, cinematic trailer with a tiny budget."
        ),
        "tools_used": "Kling AI, Gemini, Runway, AI assisted concept development, Prompt engineering, Video editing",
        "key_features": (
            "A 28 second trailer with a clear story arc, from a fun podcast night to something going wrong\n"
            "Consistent characters across shots: three friends recording a podcast in a small studio\n"
            "Cinematic details like the glowing ON AIR sign, close ups, and a ticking clock to build tension\n"
            "Lighting that shifts from warm string lights to red and blue to signal the change in mood\n"
            "Three separate AI generated clips combined into one finished trailer"
        ),
        "role": (
            "This was a group project. We came up with the concept together, and I took the lead on making the "
            "video. I used AI to help turn our concept into detailed prompts, then worked through many different "
            "AI platforms to find one that could actually produce it.\n\n"
            "I ended up generating three separate clips in Kling AI and combining them into the final trailer."
        ),
        "challenges": (
            "The biggest challenge was finding a tool that worked. I tried Gemini, Runway, and others, but the "
            "free limits ran out before I could get far, and some tools just could not produce what we wanted. "
            "I ended up in Kling AI, and even then we had to pay a little to finish. The clips also had length "
            "limits, so I had to make three separate clips and combine them.\n\n"
            "Consistency was the other challenge. AI generates each clip on its own, so keeping the same "
            "characters, studio, and lighting from shot to shot took very specific prompts and a lot of retries."
        ),
        "lessons_learned": (
            "I learned that prompting for video is a lot like writing a shot list: the more specific you are about "
            "the subject, the camera angle, the lighting, and the mood, the better the result. Using one AI to plan "
            "the concept and another to generate the video worked much better than starting from scratch.\n\n"
            "I've kept building on this. In my International Marketing class, I made a full 30 second ad for a "
            "business entering a new market in another country, and both my prompting and the AI tools themselves "
            "have improved a lot just since October. Picking the right tool and budgeting for it is now part of "
            "how I plan any AI media project."
        ),
        "image": "portfolio/img/movie_trailer.jpg",
        "image_caption": "Press play to watch the full trailer.",
        "extra_image": "",
        "extra_image_caption": "",
        "video": "portfolio/video/movie_trailer.mp4",
        "order": 3,
        "featured": True,
    },
    {
        "slug": "machine-learning-scikit-learn",
        "title": "Handwritten Digit Classifier",
        "summary": "A machine learning model that learned to recognize handwritten numbers from 0 to 9 with 97.78% accuracy.",
        "category": "Machine Learning",
        "business_problem": (
            "Businesses deal with handwritten information all the time: checks, forms, zip codes on mail, and "
            "signed paperwork. Reading it by hand is slow and expensive, so companies use machine learning to "
            "recognize handwriting automatically.\n\n"
            "In this project I trained a classification model to recognize handwritten digits, and then measured "
            "exactly where it gets confused so I would know where it needs more training."
        ),
        "tools_used": "Python, scikit-learn, K Nearest Neighbors, pandas, Matplotlib, Seaborn, VS Code",
        "key_features": (
            "Uses scikit-learn's digits dataset: 1,797 images of handwritten numbers, each an 8 by 8 grid of 64 pixels\n"
            "Splits the data into 75% for training (1,347 images) and 25% for testing (450 images)\n"
            "Trains a K Nearest Neighbors classifier, which labels a new image by looking at the most similar images it has already seen\n"
            "Correctly identified 440 of the 450 test images, a 97.78% accuracy\n"
            "Lists every wrong prediction so I can see exactly which images fooled it\n"
            "Confusion matrix heat map showing where the model needs more help in training"
        ),
        "role": (
            "I followed along in class and built the full project myself in VS Code: loading and exploring the data, visualizing sample "
            "digits, splitting the data, training the model, making predictions, and evaluating the results with "
            "an accuracy score and a confusion matrix."
        ),
        "challenges": (
            "The biggest challenge was understanding what the results actually meant. A 97.78% score sounds great, "
            "but it does not tell you where the model struggles.\n\n"
            "Reading the confusion matrix answered that. The model made 10 mistakes, and half of them were 8s: it "
            "read them as a 1, a 2, two 3s, and a 9, likely because a messy 8 shares curves and loops with those "
            "numbers. That points to 8 as the digit that needs more training examples."
        ),
        "lessons_learned": (
            "I learned the core machine learning workflow: features and labels, training versus testing data, and "
            "why you always test on images the model has never seen. Most of all, I learned that understanding a "
            "model's mistakes matters as much as its score, and I can now read a confusion matrix and explain it "
            "to someone who is not technical."
        ),
        "image": "portfolio/img/ml_digits.png",
        "image_caption": "Left: sample handwritten digits. Right: my model's confusion matrix. The diagonal shows correct answers; every number off the diagonal is a mistake.",
        "extra_image": "",
        "extra_image_caption": "",
        "video": "",
        "order": 4,
        "featured": False,
    },
    {
        "slug": "pickleball-league-manager",
        "title": "Pickleball League Manager",
        "summary": "A Django web app I built for a real client to run pickleball leagues: schedules, court assignments, scores, and live standings.",
        "category": "Web Development",
        "business_problem": (
            "Rachel, the director of pickleball at Waco Regional, was running leagues without a dedicated tool. "
            "Building fair schedules, assigning courts, tracking scores, and updating standings by hand takes "
            "hours and is easy to get wrong.\n\n"
            "Rachel came to our class and spoke to all of us about how her leagues work. I wrote down all of the "
            "details and built an app around her real process."
        ),
        "tools_used": "Python, Django, Claude, SQLite, PostgreSQL, Bootstrap 5, HTML, Django authentication, Render",
        "key_features": (
            "Organizer accounts, plus secondary admins who can help run a league\n"
            "Players join with a code and spectators get a separate view only code\n"
            "Skill levels (Beginner, Intermediate, Advanced) and divisions (Men's, Women's, Mixed Doubles)\n"
            "Automatic round robin schedule with a rolling court system, so the next game starts as soon as a court frees up\n"
            "Score entry that the organizer can open to players or keep admin only, game by game\n"
            "Live standings ranked by wins or total points, with tiebreakers\n"
            "Withdrawn teams turn into forfeits, and replacement teams take over remaining games\n"
            "Copy a meeting's games into the next week with one click\n"
            "Automated test suite covering scheduling, scoring, and standings"
        ),
        "role": (
            "When Rachel spoke to our class, I wrote down all of the information she shared and turned it into a "
            "written requirements document, including decisions like how to break ties and handle withdrawn teams. "
            "Then I built the whole app in Django using Claude as my AI coding assistant.\n\n"
            "I also focused on making it look good and easy to use, since the people using it are league organizers "
            "and players, not programmers."
        ),
        "challenges": (
            "The scheduling logic was the hardest part. Every team needs a fair number of games, teams should not "
            "play the same opponent too often, and courts should never sit empty. Real life also gets messy: teams "
            "withdraw, players need subs, and some weeks have a different number of games.\n\n"
            "I handled this by writing every rule down from Rachel's talk first, then building and testing each "
            "rule one at a time with Claude."
        ),
        "lessons_learned": (
            "I learned how much of software development happens before any code: listening to a client, capturing "
            "the details, and agreeing on what is out of scope. I also learned how to work with an AI coding "
            "assistant to build a full app. On the technical side, I learned Django models, "
            "views, templates, authentication, and how to deploy a real app with a production database."
        ),
        "image": "portfolio/img/pickleball.png",
        "image_caption": "A league's schedule page with court assignments and scores.",
        "extra_image": "",
        "extra_image_caption": "",
        "video": "",
        "demo_link": "https://pickleballleaguemanager.onrender.com/",
        "github_link": "https://github.com/bellarugani/PickleballLeagueManager",
        "demo_label": "Open the Live App",
        "order": 5,
        "featured": True,
    },
    {
        "slug": "bellas-ai-assistant",
        "title": "Bella's AI Assistant",
        "summary": "An AI chatbot built with Chatbase that lives on this website and answers visitors' questions about my background, skills, and projects.",
        "category": "Conversational AI",
        "business_problem": (
            "Recruiters and employers who visit a portfolio usually have quick questions: What is she studying? "
            "What has she built? Why should we hire her? They might not want to dig through every page, and I can't "
            "be available around the clock to answer.\n\n"
            "An AI assistant solves that by answering instantly, any time, using accurate information about me. It "
            "works like a customer service chatbot, but the \"product\" is my professional story."
        ),
        "tools_used": "Chatbase, Prompt engineering, Custom knowledge base, Guardrails, JavaScript embed, Django templates, Claude",
        "key_features": (
            "Trained on a custom knowledge file covering my education, experience, skills, and all of my portfolio projects\n"
            "Instructions that define its role, its rules, and a friendly, professional style\n"
            "Guardrails that keep it focused on me, stop it from making things up, and protect private details like my phone number\n"
            "Says when it doesn't know something and points visitors to my email instead of guessing\n"
            "Suggested questions like \"Why should we hire Bella?\" so visitors know what to ask\n"
            "Purple design that matches the rest of this website\n"
            "Embedded on every page of the site through the Django base template"
        ),
        "role": (
            "I set up the whole assistant myself. I started from a study bot I had built for class and repurposed it: "
            "I replaced its data with a knowledge file about me that I put together with Claude, rewrote its "
            "instructions and guardrails, and designed the chat bubble to match my site.\n\n"
            "Then I added Chatbase's embed code to my Django base template so the assistant shows up on every page, "
            "and tested it with the kinds of questions a recruiter would ask."
        ),
        "challenges": (
            "After I updated everything, the bot still answered like my old study bot and refused to talk about me. "
            "I traced it to the Guardrails section, which still had a rule from the class version that limited it "
            "to course topics, and that rule was blocking everything else. Once I rewrote the "
            "guardrails to focus on me, it answered correctly.\n\n"
            "Finding the right settings was also tricky, since Chatbase splits the bot's look, its behavior, and its "
            "embed code across different pages."
        ),
        "lessons_learned": (
            "I learned that a chatbot is only as good as the information and rules you give it. The knowledge base "
            "controls what it knows, the instructions control how it talks, and the guardrails control what it is "
            "allowed to do. When something goes wrong, you have to check every layer. I also learned to keep the "
            "knowledge file in sync with my website so the bot and the site always say the same thing."
        ),
        "image": "portfolio/img/chatbot.png",
        "image_caption": "Setting up the chat bubble in Chatbase. Try it yourself: click the chat bubble in the bottom corner of this page.",
        "extra_image": "",
        "extra_image_caption": "",
        "video": "",
        "order": 6,
        "featured": True,
    },
]

SKILLS = [
    ("AI and Automation", "AI agents", "n8n workflows, LangChain, multi agent design"),
    ("AI and Automation", "Prompt engineering", "System prompts, tool instructions, structured outputs"),
    ("AI and Automation", "Machine learning", "Classification models with scikit-learn"),
    ("AI and Automation", "Generative AI", "Google AI Studio, OpenAI, Claude, AI video"),
    ("AI and Automation", "Chatbots", "Chatbase, knowledge bases, guardrails"),
    ("AI and Automation", "API integration", "Adzuna, Google Sheets, Gmail, OpenAI, Claude"),
    ("Programming and Data", "Python", "pandas, Matplotlib, Seaborn, scikit-learn"),
    ("Programming and Data", "Excel", "Data analysis and PivotTables"),
    ("Programming and Data", "Microsoft Office", "Word, PowerPoint, Outlook, and Teams"),
    ("Programming and Data", "Databases and SQL", "Database design and normalization"),
    ("Programming and Data", "Systems analysis", "Requirements gathering and client interviews"),
    ("Programming and Data", "Git, GitHub, and VS Code", "Version control, virtual environments, debugging"),
    ("Web Development", "Django", "Models, views, templates, authentication"),
    ("Web Development", "HTML and Bootstrap", "Clean, responsive page design"),
    ("Web Development", "Deployment", "Render and PostgreSQL"),
    ("Web Development", "WordPress", "Publishing and updating website content"),
    ("Marketing and Business", "SEO strategy", "SEO optimized blogs, website audits, weekly SEO reporting"),
    ("Marketing and Business", "Social media planning", "Content planning and event promotion"),
    ("Marketing and Business", "Graphic design", "Branded assets from concept to production ready artwork"),
    ("Marketing and Business", "Photography and videography", "Planning, filming, and editing video"),
    ("Marketing and Business", "Mailchimp", "Email marketing"),
    ("Marketing and Business", "Project management", "Cross functional collaboration and managing multiple projects"),
]

EXPERIENCE = [
    {
        "kind": "education", "order": 1,
        "title": "Bachelor of Business Administration, Management Information Systems and Marketing",
        "organization": "Baylor University, Hankamer School of Business",
        "location": "Waco, Texas",
        "dates": "May 2027",
        "details": "GPA: 3.4",
    },
    {
        "kind": "education", "order": 2,
        "title": "Study Abroad Program",
        "organization": "Maastricht University",
        "location": "Maastricht, Netherlands",
        "dates": "August to December 2025",
        "details": "Studied international business, marketing strategy, and global management while collaborating on team projects in a multicultural academic environment",
    },
    {
        "kind": "work", "order": 3,
        "title": "Marketing Intern (Remote since September 2026)",
        "organization": "KPS Global",
        "location": "Fort Worth, Texas",
        "dates": "June 2026 to Present",
        "details": (
            "Planned and filmed a companywide Fourth of July video from concept to final cut, coordinating with executive leadership and employees across departments\n"
            "Wrote, published, and SEO optimized a full installation guide blog for the company website\n"
            "Designed the 2027 customer calendar graphic and additional branded marketing assets from concept through production ready artwork\n"
            "Conducted website audits and supported social media planning, weekly SEO reporting, and SOPs\n"
            "Group member for the KPS Global companywide Innovation Challenge; partnered with a cross departmental team to develop and pitch a new business concept that won and will be further developed"
        ),
    },
    {
        "kind": "work", "order": 8,
        "title": "Employee",
        "organization": "Isabelle et Vincent, family owned French bakery",
        "location": "",
        "dates": "Summers 2022 and 2023",
        "details": (
            "Processed 100+ customer sales per day with precision, supporting operational flow and product line performance during peak seasons\n"
            "Promoted featured and seasonal products and optimized visual displays, driving stronger customer engagement and supporting peak season sales growth"
        ),
    },
    {
        "kind": "work", "order": 4,
        "title": "Vice President",
        "organization": "Driving Club at Baylor University",
        "location": "",
        "dates": "August 2025 to Present",
        "details": (
            "Developed and implemented event promotion plans using social media and campus outreach, expanding event visibility and boosting student participation by 30%\n"
            "Built partnerships with three key sponsors and collaborated with vendors to manage logistics, ensuring successful delivery of all club events"
        ),
    },
    {
        "kind": "work", "order": 5,
        "title": "Events Coordinator",
        "organization": "Driving Club at Baylor University",
        "location": "",
        "dates": "August 2024 to May 2025",
        "details": (
            "Proactively reached out to and built relationships with local businesses to plan and host a variety of club events, coordinating details from initial outreach through final execution\n"
            "Grew event attendance by promoting events through targeted outreach and cultivating community partnerships, helping expand the club's presence both on and off campus"
        ),
    },
    {
        "kind": "work", "order": 6,
        "title": "Tabling Chair, Think Pink Philanthropy",
        "organization": "Zeta Tau Alpha",
        "location": "Waco, Texas",
        "dates": "August 2026 to Present",
        "details": (
            "Manage all Think Pink philanthropy tabling logistics from start to finish, including scheduling, table setup, and material preparation, to maximize fundraising visibility and engagement across campus\n"
            "Recruit, organize, and coordinate chapter members to staff tables, driving consistently high participation and helping the chapter meet its philanthropy fundraising goals"
        ),
    },
    {
        "kind": "work", "order": 7,
        "title": "Presidential Coordinator Chair, Think Pink Philanthropy",
        "organization": "Zeta Tau Alpha",
        "location": "Waco, Texas",
        "dates": "January 2025 to May 2026",
        "details": (
            "Appointed Committee Chair and led Think Pink philanthropy strategy, targeting 100 campus presidents to drive high impact engagement and successful event execution\n"
            "Managed event logistics and coordinated with chapter leaders and Baylor administrators to ensure smooth and compliant execution"
        ),
    },
    {
        "kind": "leadership", "order": 9,
        "title": "Volunteering and Organizations",
        "organization": "Community and campus",
        "location": "",
        "dates": "",
        "details": (
            "100+ hours serving SASO and other local community organizations\n"
            "Women in Business, Zeta Tau Alpha, Driving Club at Baylor, McBride Worldwide Ambassador"
        ),
    },
]


class Command(BaseCommand):
    help = "Load Bella's projects, skills, and resume into the database."

    def add_arguments(self, parser):
        parser.add_argument("--update", action="store_true",
                            help="Replace everything with the text in this file")

    def handle(self, *args, **options):
        if options["update"]:
            # Remove anything no longer in this file, then overwrite the rest
            Project.objects.exclude(slug__in=[p["slug"] for p in PROJECTS]).delete()
            Skill.objects.all().delete()
            Experience.objects.all().delete()
            save = "update_or_create"
        else:
            save = "get_or_create"  # only adds what is missing

        for data in PROJECTS:
            getattr(Project.objects, save)(slug=data["slug"], defaults=data)
        for order, (category, name, description) in enumerate(SKILLS):
            getattr(Skill.objects, save)(
                name=name, defaults={"category": category, "description": description, "order": order}
            )
        for data in EXPERIENCE:
            getattr(Experience.objects, save)(title=data["title"], organization=data["organization"], defaults=data)

        self.stdout.write(self.style.SUCCESS(
            f"Loaded {Project.objects.count()} projects, {Skill.objects.count()} skills, "
            f"{Experience.objects.count()} resume entries."
        ))
