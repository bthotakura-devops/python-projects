📊 Medium Analytics — Simple Python Scraper + Metrics API

This is a beginner-friendly Python + DevOps project that scrapes a Medium profile and exposes article analytics on a small local API endpoint:

http://localhost:8000/metrics


The project collects:

Total number of Medium articles

Article titles

Article URLs

Last updated timestamp

Lightweight. Easy. Perfect for learning.

🧠 Project Architecture (Whiteboard Style)
               +---------------------------+
               |     Medium Profile Page    |
               | (titles, articles, links) |
               +-------------+-------------+
                             |
                             | fetch HTML
                             v
          +---------------------------------------------+
          |                 scraper.py                  |
          |  - Downloads Medium profile HTML            |
          |  - Extracts article titles + URLs           |
          +---------------------+-----------------------+
                               |
                               | pass data
                               v
          +---------------------------------------------+
          |                 server.py                   |
          |  - Creates /metrics endpoint                |
          |  - Returns analytics as JSON                |
          +---------------------+-----------------------+
                               |
                               v
              +--------------------------------------+
              | http://localhost:8000/metrics        |
              | Displays JSON analytics              |
              +--------------------------------------+

📦 Features
✔ Scrapes your Medium profile

(grabs all <h2> article titles + URLs)

✔ Exposes analytics via a local API

at /metrics on port 8000.

✔ Pure Python — no DB, no frameworks

just requests, BeautifulSoup, and built-in http.server.

✔ Great learning project

Python + Web Scraping + JSON + DevOps Observability.

📁 Folder Structure
medium-analytics/
│
├── scraper.py            # Scrapes Medium profile
├── server.py             # Serves /metrics endpoint
├── images/               # Whiteboard diagrams (optional)
├── articles.json         # (optional) saved data sample
└── README.md             # Project documentation

🛠 Installation
1. Clone the repo
git clone https://github.com/bthotakura-devops/python-projects
cd python-projects/medium-analytics

2. Create virtual environment
python3 -m venv venv
source venv/bin/activate

3. Install dependencies
pip install requests beautifulsoup4

▶️ Run the Project
Start the metrics server:
python3 server.py


You should see:

Server running at http://localhost:8000/metrics

Open metrics in browser:
http://localhost:8000/metrics

📊 Example Metrics Output
{
  "total_articles": 1,
  "last_updated": "2025-11-13 13:23:12",
  "articles": [
    {
      "title": "Understanding SSL Certificate Bundles — The Simple Way",
      "url": "https://medium.com/@bhargavit13/understanding-ssl-certificate-bundles..."
    }
  ]
}

🔗 Medium Article (Full Explanation — No Code)

You can read the full explanation here:

👉 https://medium.com/@bhargavit13

This GitHub repo contains the entire code for the project.

🚀 Future Enhancements

Planned next steps:

Track follower count

Track clap count

Add daily metrics history

Turn metrics into Prometheus exporter

Build Grafana dashboard

Add Dockerfile

Deploy to AWS EC2

Deploy to Kubernetes

👩‍💻 Author

Bhargavi Thotakura
Medium: https://medium.com/@bhargavit13

GitHub: https://github.com/bthotakura-devops

⭐ Summary

A simple, practical project that’s great for:

Python beginners

DevOps engineers

Anyone learning observability

Anyone preparing for interviews

Feel free to fork, improve, and share!
