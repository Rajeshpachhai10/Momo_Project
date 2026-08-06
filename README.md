# 🥟 Momo Restaurant

A full-stack restaurant web application built with Django and Bootstrap 5, dedicated to authentic Nepalese Momo — exploring varieties, flavors, and everything in between.

## 🌐 Live Demo

🔗 [myrestaurant.pythonanywhere.com](https://myrestaurant.pythonanywhere.com)

## 📌 About the Project

Momo Restaurant is a restaurant-themed full-stack web application showcasing authentic Nepalese momo. The site features a dynamic menu with category filtering, user authentication, image uploads for each dish, and a contact form for visitors.

> "Bringing authentic Nepalese flavors to your table since 2008."

Built as a full-stack portfolio project covering real-world concepts like authentication, image handling, category filtering, and dynamic content management — deployed live on PythonAnywhere.

## ✨ Features

- 🔐 **User Authentication** — Register, Login, and Logout functionality
- 🖼️ **Image Upload** — Each momo item supports image uploads
- 🗂️ **Category Filter** — Filter menu by Chicken, Buff, Pork, and Veg Momos
- 📬 **Contact Form** — Visitors can send messages directly through the site
- 🛵 **Services Section** — Dine-In, Takeaway & Delivery, and Catering information
- ⭐ **Testimonials** — Customer reviews section
- 📱 **Fully Responsive** — Mobile-friendly UI using Bootstrap 5
- 🌍 **Live Deployed** — Hosted on PythonAnywhere

## 🍽️ Menu Highlights

| Item | Category | Price |
|---|---|---|
| Veg C Momo | Veg | रु 120 |
| Chicken Chilly Momo | Chicken | रु 170 |
| Pork Chilly Momo | Pork | रु 190 |
| Buff Chilly Momo | Buff | रु 190 |

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Frontend | HTML5, CSS3, JavaScript, Bootstrap 5 |
| Backend | Python, Django |
| Database | SQLite |
| Auth | Django built-in authentication |
| Deployment | PythonAnywhere |

> **Note on database:** SQLite is used here instead of PostgreSQL because PythonAnywhere's free tier doesn't provide a managed PostgreSQL service — SQLite works well for a project at this scale and keeps deployment simple within the free-tier constraints.

## ⚙️ Getting Started

```bash
# 1. Clone the repo
git clone https://github.com/Rajeshpachhai10/Momo_Project.git
cd Momo_Project

# 2. Create and activate virtual environment
python -m venv myenv
myenv\Scripts\Activate.ps1   # Windows PowerShell

# 3. Install dependencies
pip install -r requirements.txt

# 4. Apply migrations
python manage.py migrate

# 5. Run the server
python manage.py runserver
```

Visit → http://127.0.0.1:8000

## 🚀 Deployment

Deployed on [PythonAnywhere](https://www.pythonanywhere.com), using SQLite as the database and PythonAnywhere's built-in static/media file serving.

## 🙋 Author

**Rajesh Pachhai**
GitHub: [@Rajeshpachhai10](https://github.com/Rajeshpachhai10)
Live Site: [myrestaurant.pythonanywhere.com](https://myrestaurant.pythonanywhere.com)

## 📄 License

This project is open source and available under the MIT License.
