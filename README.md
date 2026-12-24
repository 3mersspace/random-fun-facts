# Random Fun Facts

A small web app that shows a random fun fact over a random background image.
FastAPI backend, plain HTML/CSS/JavaScript frontend.

- Facts: [Useless Facts API](https://uselessfacts.jsph.pl)
- Backgrounds: [Lorem Picsum](https://picsum.photos)

## Run locally
```bash
pip install -r requirements.txt
cd backend
uvicorn main:app --reload
```
Then open `frontend/index.html` in your browser. Refresh the page for a new fact.
