# Portfolio Showcase

A personal portfolio web application built with **Python Django**.  
This project helped me transition from Java Spring Boot to Python Django and learn web development in a full-stack context. It is a minimalistic yet functional platform to showcase projects with images, descriptions, and CRUD operations.

---
📂 Folder Structure
Portfolio_showcase/
├── media/               # Uploaded images
├── portfolio/           # Django app
│   ├── templates/
│   ├── static/
│   ├── views.py
│   ├── models.py
│   └── urls.py
├── manage.py
├── db.sqlite3           # SQLite database
└── .gitignore

## 🛠 Features

- **User Authentication:** Login, Logout, and Registration using Django’s built-in authentication system.  
- **Portfolio Management:** Authenticated users can add, edit, and delete portfolio entries.  
- **Image Uploads:** Upload project images to visually enhance your portfolio entries.  
- **Search Functionality:** Search projects by title or description.  
- **Dark/Light Mode:** Toggle between dark and light themes dynamically.  
- **Responsive UI:** Works seamlessly on desktop and mobile devices.  

---

## ⚡ Technologies Used

- **Backend:** Python 3, Django  
- **Frontend:** Bootstrap 5, Jinja2 templating  
- **Database:** SQLite (default Django database)  
- **Version Control:** Git, GitHub  

---

## 🔄 Similarities Between Spring Boot and Django

Coming from a Java Spring Boot background, I noticed several parallels that made the transition smoother:

| Concept                | Spring Boot                    | Django                     |
|------------------------|--------------------------------|----------------------------|
| Controllers            | `Controller.java`              | `views.py`                 |
| Templates              | Thymeleaf or JSP               | Jinja2 (Django templates) |
| Models                 | `Entity.java` / JPA            | `models.py`                |
| Routing / Endpoints    | `@RequestMapping` / REST       | `urls.py`                  |
| Services / Logic Layer | `Service.java`                 | Typically in `views.py` or separate `services.py` |
| Static Files           | `resources/static`             | `static/`                  |
| Form Handling          | Spring Forms                   | Django Forms               |

These similarities made it easier for me to adapt and build this project efficiently.

---

## 🚀 Learning Experience

- Transitioned from **Java Spring Boot** to **Python Django** with ease.  
- Learned to implement CRUD functionality, user authentication, and image uploads.  
- Gained experience integrating front-end **Bootstrap UI** with Django templates.  
- Explored **dark/light theme toggling** and responsive design.  
- Sparked an interest in diving deeper into **Python** and exploring **AI and ML** next.

---

## 💻 Installation

1. **Clone the repository**
```bash
git clone https://github.com/SahilNijhawan02/Portfolio_showcase.git
cd Portfolio_showcase

"Create virtual environment & activate"
->bash
python3 -m venv .venv
source .venv/bin/activate   # On Linux/Mac
.venv\Scripts\activate      # On Windows

Install dependencies
->bash
pip install -r requirements.txt

Apply migrations
->bash
python manage.py migrate

Run the server
->bash
python manage.py runserver

Visit http://127.0.0.1:8000/ in your browser.
