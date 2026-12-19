# Gig-Copilot & Operations HUD Demo

A portfolio collection containing:

- a Streamlit gig-profit calculator in `app.py`
- a standalone `index.html` operations-HUD concept with no backend or live integrations

The static operations demo uses fictional names, data, workflows, and schedule values. It does not collect or transmit member, patient, employee, or customer records and is not a production compliance or medical system.

## Run the Streamlit app

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

## Preview the operations HUD

Open `index.html` directly in a browser, or serve the repository locally:

```bash
python -m http.server 8080
```

Then visit `http://localhost:8080/index.html`.

## GitHub Pages

Enable Pages in **Settings → Pages → Deploy from a branch**, choose `main`, and use the `/ (root)` folder. The static demo will be available at the repository Pages URL.