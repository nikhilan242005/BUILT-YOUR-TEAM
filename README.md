# BUILT YOUR TEAM — Cricket Auction

This project keeps your supplied cricket-auction frontend and adds a Flask backend, SQLite-free JSON state storage, PWA install support, offline caching, and the new logo.

## Run on Windows

1. Install Python 3.10 or newer.
2. Open this folder in VS Code.
3. Open Terminal in this folder and run:

```bash
python -m venv venv
venv\\Scripts\\activate
pip install -r requirements.txt
python app.py
```

4. Open `http://127.0.0.1:5000` on the computer.

## Open on phones on the same Wi-Fi (local network)

Run the server on the computer, find its local IPv4 address using `ipconfig`, then open `http://YOUR-COMPUTER-IP:5000` on each phone connected to the same Wi-Fi. Allow Python through Windows Firewall if prompted.

## Install on a phone

Open the hosted HTTPS website in Chrome/Safari and choose **Add to Home Screen** / **Install app**. The service worker caches the app shell and the existing browser localStorage keeps that phone's working copy available offline.

## Important: what offline means

- One phone can reopen and use its previously saved auction data offline after the app has loaded once.
- Multiple phones share the same auction state while they can reach the backend (internet hosting, or a local Wi-Fi network with the server computer running).
- If the computer/server is switched off, phones cannot exchange live bids or sync with one another. A backend must be running somewhere for shared multi-phone live auction data. For shared access from anywhere, deploy to a hosting provider such as Render; this requires internet.
- Free hosting may sleep and local filesystem data may not be durable across redeploys. For a real public launch, use persistent storage (PostgreSQL or a persistent disk) and test simultaneous bidding.

## Deployment

Push this folder to GitHub and connect the repository to Render. The included `render.yaml`, `requirements.txt`, and `Procfile` configure the service. The start command is `gunicorn app:app`.

## Project structure

```
built_your_team_project/
├── app.py
├── requirements.txt
├── Procfile
├── render.yaml
├── README.md
├── templates/
│   └── index.html
├── static/
│   ├── manifest.json
│   ├── service-worker.js
│   └── images/
│       └── logo.png
└── data/
    └── auction_state.json   (created automatically after first save)
```

## Current backend scope

The existing frontend still manages auction actions and browser-side state. The backend stores and restores a shared snapshot of that state. This is a first integration, not yet a transaction-safe real-time bidding engine with user accounts, role-based server authorization, or conflict resolution. Those should be added before a public competitive launch.
