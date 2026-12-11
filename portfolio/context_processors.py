"""
Your personal info in ONE place.
Every page can use these values, so if your email changes
you only edit it here.
"""


def owner_info(request):
    return {
        "owner": {
            "name": "Bella Rugani",
            "full_name": "Isabella S. Rugani",
            "initials": "BR",
            "tagline": "MIS and Marketing",
            "school": "Baylor University, Hankamer School of Business",
            "email": "isabella.s.rugani@gmail.com",
            "linkedin": "https://www.linkedin.com/in/bella-rugani/",
            "github": "https://github.com/bellarugani",
            "location": "Fairfield, Connecticut",
        }
    }
