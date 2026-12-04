from fastapi import FastAPI

app = FastAPI()   # crée notre application

@app.get("/")    # indique que cette fonction répond aux requêtes HTTP GET envoyées à l'adresse principale
def accueil():
    return {"message": "Mon API fonctionne !"}