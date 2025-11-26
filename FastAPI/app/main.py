from fastapi import FastAPI
from .schemas import Note,Tag,Relation


app = FastAPI()

#auth endpoints

@app.get("/auth/login")
def login():
    return {"message": "Login endpoint"}

@app.get("/auth/register")
def register():
    return {"message": "Register endpoint"}


#notes endpoints

@app.get("/notes")
def all_notes(tags : list[Tag] | None = None,limit : int = 10,offset : int = 0):
    return {"tags":tags,"limit":limit,"offset":offset}

@app.post("/notes")
def create_note(note:Note):
    return {"message" : "Note succesfully created"}

@app.put("/notes/{note_id}")
def update_note(note_id : int,note):
    return {"message" : f"Note with id {note_id} is updated successfully"}

@app.delete("/notes/{note_id}")
def delete_note(note_id):
    return {"message" : f"Note with id {note_id} is deleted successfully"}

@app.get("/notes/{note_id}")
def note_details(note_id):
    return {"message" : f"Details of notes with id {note_id}"}

#tags endpoints
@app.post("/tags")
def create_tag(tag:Tag):
    return {"message" : f"Tag {tag} is created successfully"}


@app.get("/tags")
def all_tags():
    return {"message" : "All tags"}

@app.get("/tags/{tag_id}")
def notes_with_tag_id(tag_id):
    return {"message" : "List of all tags with {tag_id}"}

#relations endpoints

@app.post("/notes/{note_id}/relations")
def create_relation(relation : Relation):
    return {"message" : "Relation created"}

@app.get("/notes/{note_id}/relations")
def list_relations(direction : str):
    return {"message" : "Relations with nodes"}

#graphs

@app.get("/graph/ego/{note_id}")
def ego():
    return {"message" : "List of the ego"}


