# Profile and availability

Ankit Pundhir is a Full Stack Developer with 2 years of experience building web applications. Python and Django are his strongest technologies.

He has approximately 1.5 years of hands-on experience at AyushPay working with Python, Django, Django REST Framework (DRF), Postman, and third-party integrations.

Ankit is based in Greater Noida, India. He completed a B.Tech in Computer Science and Engineering at Galgotias University from 2020 to 2024, with a CGPA of 7.41.

Ankit is listed as an immediate joiner.

# Technical skills

Languages: Python (strong), JavaScript (ES6+), and SQL.

Backend: Django, Django REST Framework (DRF), Celery, and Celery Beat.

Frontend: React.js, Tailwind CSS, and Vue.js.

Data technologies: PostgreSQL and Redis; MongoDB exposure.

Security and testing: JWT, OAuth2, SSO, RBAC, CORS, CSRF, and Pytest.

# AyushPay and Nikunj Technologies experience

Ankit worked as a Full Stack Software Developer at AyushPay (Nikunj Technologies) in Gurgaon for approximately 1.5 years.

During approximately 1.5 years at AyushPay, Ankit focused on Python and Django backend development; Python is his strongest language. He used Postman to test and debug Django REST Framework (DRF) APIs, engineered 100+ DRF endpoints and Celery tasks for payments, subscriptions, and idempotent webhooks, and integrated 2+ third-party healthcare and diagnostic vendors using SSO and encrypted payloads. These systems supported approximately 120 daily transactions.

He secured APIs with JWT, OAuth2, and RBAC.

He optimized PostgreSQL and ORM queries, used Redis caching, and built user interfaces with React.js and Tailwind CSS.

# Hospital onboarding and partner module

Ankit owned the Hospital Onboarding and Partner Management module at AyushPay, built with Django, Django REST Framework, and PostgreSQL. The module supports 100+ partner hospitals.

The module used a single-request nested serializer API, conditional and uniqueness validations, and ArrayField, JSONField, and relational data modeling.

The module included backward-compatible database migrations and had zero reported production bugs.

# Diagnostic lab booking and personal projects

Ankit built AyushPay's Diagnostic Lab Test Booking and Checkout flow with React.js, Tailwind CSS, and Django REST Framework. It included webhook-driven status updates and an animated add-to-cart experience.

His personal frontend projects include VirtualR, built with React.js, Vite, and Tailwind CSS, and Ochi, featuring GSAP scroll animations and Tailwind CSS.

# Recruiter questions and answers

Recruiter question: “Tell me about yourself.” Answer: Ankit is a Full Stack Developer with 2 years of experience. Python and Django are his strongest technologies, and he has approximately 1.5 years of hands-on AyushPay experience building backend APIs and third-party integrations.

Recruiter question: “What is your strongest programming language?” Answer: Python is Ankit's strongest language. He has used Python with Django and Django REST Framework for backend development and API work.

Recruiter question: “What is your REST API experience?” Answer: Ankit has worked on 100+ Django REST Framework endpoints. He used Postman to test and debug APIs.

Recruiter question: “How have you worked with third-party integrations?” Answer: At AyushPay, Ankit integrated 2+ healthcare and diagnostic vendors, including SSO and encrypted payloads.

Recruiter question: “What is an important module you worked on?” Answer: Ankit owned the Hospital Onboarding and Partner Management module at AyushPay. It supports 100+ partner hospitals and uses Django REST Framework, PostgreSQL, nested serializers, and validation rules.

Recruiter question: “How have you handled asynchronous work and webhooks?” Answer: Ankit built Celery tasks for payment and subscription workflows and worked on idempotent webhooks for systems supporting approximately 120 daily transactions.

Recruiter question: “How do you secure APIs?” Answer: Ankit has secured APIs using JWT, OAuth2, and RBAC.

Recruiter question: “What database and frontend work have you done?” Answer: Ankit has optimized PostgreSQL and Django ORM queries, used Redis caching, and built interfaces with React.js and Tailwind CSS.

Recruiter question: “What is your availability?” Answer: Ankit is listed as an immediate joiner.

# Portfolio project

Ankit's portfolio project has a React.js frontend and a Django REST Framework backend. The frontend is deployed on Vercel, the backend on Render, and PostgreSQL data is hosted on Neon.

The backend exposes public read-only GET APIs at /api/v1/companies/ and /api/v1/technologies/. Company and Technology are separate models connected through a many-to-many relationship, so one company can be associated with multiple technologies and a technology can be shared by multiple companies.

The portfolio enquiry form sends a POST request to /api/v1/enquiries/. Django REST Framework validates and stores the visitor's name, email, optional company, project type, and message. After saving the enquiry, the backend attempts to send an email notification containing the submitted details. The enquiry endpoint is rate limited.

The portfolio AI assistant accepts POST requests at /api/v1/assistant/chat/. It uses curated public profile facts, splits them into paragraph-sized knowledge chunks, creates 384-dimensional Gemini embeddings, and stores the vectors in PostgreSQL with pgvector. At question time, it retrieves relevant active public chunks by cosine similarity and asks Gemini to answer from those facts.

The assistant returns source references with its answers and uses a fixed fallback when it cannot retrieve sufficiently relevant public information. The Gemini API key stays in the backend environment and is not sent to the React frontend.
