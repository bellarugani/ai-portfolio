#!/usr/bin/env bash
# Render runs this every time the site starts.
set -o errexit
python manage.py collectstatic --no-input   # gather CSS and images
python manage.py migrate                    # build or update the database tables
python manage.py load_portfolio             # fill in projects, skills, resume
gunicorn portfolio_site.wsgi:application    # start the web server
