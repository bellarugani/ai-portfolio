# Bella Rugani AI Portfolio

My final project for the Artificial Intelligence course at Baylor: a Django portfolio website that shows everything I built this semester.

Pages: Home, About, Projects, one detail page per project, Skills, Resume, Contact, plus a private Inbox for messages (login required).

---

## How the project is organized

```
AIPortfolio/
  manage.py                  Django's command tool (runserver, migrate, etc.)
  requirements.txt           The packages the site needs
  start.sh                   What Render runs to start the live site
  portfolio_site/            Project settings
    settings.py              Database, installed apps, static files
    urls.py                  Top level web addresses (admin, login, logout)
  portfolio/                 The app with all the real content
    models.py                Database tables: Project, Skill, Experience, ContactMessage
    views.py                 One function per page
    urls.py                  Web address for each page
    forms.py                 The contact form
    admin.py                 What shows in /admin
    context_processors.py    Your email, LinkedIn, GitHub (edit these!)
    management/commands/
      load_portfolio.py      All the project, skill, and resume text
    templates/portfolio/     The HTML for each page
    static/portfolio/css/    style.css, the purple theme
    static/portfolio/img/    Project screenshots and diagrams
```

**How a page works:** someone visits `/projects/` → `urls.py` sends them to the `project_list` view → the view grabs every Project from the database → it hands them to `project_list.html` → the browser shows the page.

---

## Part 1: Run it on your Mac

1. Open **VS Code**, then **File > Open Folder** and pick `AIPortfolio`.
2. Open the terminal: **Terminal > New Terminal**.
3. Create a virtual environment (a private box of packages just for this project):
   ```
   python3 -m venv portfoliovenv
   ```
4. Turn it on (you'll see `(portfoliovenv)` at the start of the line):
   ```
   source portfoliovenv/bin/activate
   ```
5. Install the packages:
   ```
   pip install -r requirements.txt
   ```
6. Build the database tables:
   ```
   python manage.py migrate
   ```
7. Load your projects, skills, and resume:
   ```
   python manage.py load_portfolio
   ```
8. Make your login (for /admin and the Inbox). Pick any username and password:
   ```
   python manage.py createsuperuser
   ```
9. Start the site:
   ```
   python manage.py runserver
   ```
10. Open **http://127.0.0.1:8000** in your browser.

To stop the server, click in the terminal and press **Control + C**.
Next time, you only need steps 4 and 9.

---

## Part 2: Edit your content

**After you get new files from Claude:** run these two lines so your database picks up the changes:
```
python manage.py migrate
python manage.py load_portfolio --update
```
(`--update` replaces your projects, skills, and resume with the text in `load_portfolio.py`.)

**Easiest way to edit:** go to **http://127.0.0.1:8000/admin**, log in, and click Projects, Skills, or Experiences. Every field has a hint under it.

**Things to edit before your interview:**
* `portfolio/context_processors.py`: your real email, LinkedIn, and GitHub links
* Your GitHub link in `portfolio/context_processors.py`
* The live Render link for the Pickleball app (`demo_link` in `load_portfolio.py`)

**Changing a screenshot:** put the image in `portfolio/static/portfolio/img/`, then in /admin set the project's Image field to `portfolio/img/yourfile.png`.

---

## Part 3: Put it on GitHub

1. Go to github.com and create a **new repository** named `ai-portfolio` (Public, no README).
2. In the VS Code terminal, inside the `AIPortfolio` folder:
   ```
   git init
   git add .
   git commit -m "AI portfolio website"
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/ai-portfolio.git
   git push -u origin main
   ```
The `.gitignore` file keeps your database, virtual environment, and secrets off GitHub.

---

## Part 4: Deploy on Render

1. Go to render.com and sign in with GitHub.
2. Click **New > Web Service** and choose your `ai-portfolio` repository.
3. Fill in:
   * **Language:** Python 3
   * **Build Command:** `pip install -r requirements.txt`
   * **Start Command:** `bash start.sh`
   * **Instance Type:** Free
4. Under **Environment Variables**, add:

   | Key | Value |
   | --- | --- |
   | `DJANGO_SECRET_KEY` | any long random string of letters and numbers |
   | `DJANGO_DEBUG` | `False` |
   | `PYTHON_VERSION` | `3.13.1` |

5. Click **Create Web Service**. In a few minutes you'll get a link ending in `.onrender.com`. That's your live site.

**Good to know:** the free plan erases the SQLite database when the site restarts. `start.sh` reloads your projects every time, so the site never looks empty. But edits you make in the live /admin, and contact messages, will disappear on restart. Make content edits in `load_portfolio.py` (then push to GitHub), or add a free Render Postgres database and set `DATABASE_URL` to its Internal Database URL to keep everything permanently.

To log in on the live site, open the **Shell** tab on Render and run `python manage.py createsuperuser`.
