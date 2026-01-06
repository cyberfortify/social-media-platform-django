# 📱 Social Media Platform – Django

A **full-featured social media platform** built using **Django**, implementing modern social networking features such as authentication, posts, likes, comments, friends, privacy controls, search, and **real-time notifications using WebSockets**.


## 📌 Project Overview

This project is developed as part of **Month 2 – Web Development (Django)** for **The Developers Arena**.

The application replicates core features of popular social media platforms (Instagram/Facebook-style behavior) with a focus on:

* Clean backend architecture
* Secure authentication
* Scalable design
* Real-time interactions


## 🚀 Features

### 🔐 Authentication & User Management

* User registration, login, logout (secure POST-based logout)
* Profile creation using `UserProfile`
* Profile editing (bio, profile picture, cover photo, location, website)
* Auto profile creation using Django signals


### 📝 Posts & Interactions

* Create posts with text and images
* Like / Unlike posts
* Comment on posts
* Optimized queries using `select_related` & `prefetch_related`
* Chronological feed


### 👥 Social Features

* Follow / Unfollow users
* Friend request system:

  * Send request
  * Accept / Reject request
* Mutual follow = Friend
* Friends list & friend request page


### 🔒 Privacy Controls

* Public / Private account toggle
* Private profiles:

  * Posts visible only to friends
  * Follow blocked until friend request is accepted
* Instagram-style behavior:

  * Add Friend button for private accounts
  * Auto mutual follow after acceptance


### 🔍 Search

* Search users by username/email
* Search posts by content
* Integrated search bar in navbar


### ⚡ Real-Time Notifications (Advanced)

* Implemented using **Django Channels + WebSockets**
* Instant notifications for:

  * Likes
  * Comments
  * Friend requests
  * Follows
* No page refresh required
* ASGI-based architecture with Daphne


## 🧠 Technology Stack

| Layer           | Technology                  |
| --------------- | --------------------------- |
| Backend         | Django                      |
| Real-time       | Django Channels, WebSockets |
| Database        | SQLite (dev)                |
| Frontend        | HTML, Bootstrap, JavaScript |
| Auth            | Django Authentication       |
| Server          | ASGI (Daphne)               |
| Version Control | Git & GitHub                |


## 📁 Project Structure

```
project/
├── manage.py
├── db.sqlite3
├── requirements.txt
├── social_platform/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   ├── wsgi.py
├── users/
├── posts/
├── friends/
├── notifications/
├── api/
├── templates/
│   ├── base.html
│   ├── users/
│   ├── posts/
│   ├── friends/
│   ├── notifications/
│   ├── search/
├── static/
├── media/
└── venv/
```


## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/cyberfortify/social-media-platform-django.git
cd social-media-platform-django
```


### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
```

Activate:

```bash
venv\Scripts\activate   # Windows
```


### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```


### 4️⃣ Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```


### 5️⃣ Create Superuser

```bash
python manage.py createsuperuser
```


### 6️⃣ Run Development Server

```bash
python manage.py runserver
```

Open:

```
http://127.0.0.1:8000/
```

Admin Panel:

```
http://127.0.0.1:8000/admin/
```

## 🔔 WebSocket Setup (Important)

This project uses **Django Channels + Daphne** for real-time notifications.

### Required Packages:

```bash
pip install channels daphne
```

### Key Configurations:

* `ASGI_APPLICATION` enabled
* `ProtocolTypeRouter` configured
* WebSocket routing in `notifications/routing.py`
* Consumer in `notifications/consumers.py`

## 🧪 Testing the Application

### Test Scenarios:

1. Register two users
2. Create posts
3. Like/comment posts
4. Send friend request
5. Accept request → auto mutual follow
6. Enable private account → test access restriction
7. Like a post → real-time notification appears


## 🚧 Future Enhancements

* Django REST Framework (API for mobile apps)
* JWT authentication
* React frontend
* Cloud deployment (Railway / Render)
* Automated testing
* Performance optimization
* Docker support


## 📜 License

This project is developed for educational and learning purposes.


## 🙌 Acknowledgements

* Django Documentation
* Django Channels
* The Developers Arena


### ⭐ If you like this project, give it a star on GitHub!

