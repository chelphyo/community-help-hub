from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from personal_details_service import read_people, create_person, search_by_email

app = FastAPI()

class PersonalDetailsCreate(BaseModel):
    first_name: str
    last_name: str
    email: str

@app.get("/")
def home():
    return {"message": "API is running"}

@app.get("/personal-details")
def get_personal_details():
    try:
        rows = read_people()
        
        result = []
        for row in rows:
            result.append({
                "id": row[0],
                "first_name": row[1],
                "last_name": row[2],
                "email": row[3]
            })
        return result
    except Exception as e:
        print(f"API Error (GET /personal-details): {e}")
        raise HTTPException(status_code=500, detail="Could not retrieve personal details.")

@app.get("/personal-details/search")
def search_person_by_email(email: str):
    try:
        rows = search_by_email(email)
        
        result = []
        for row in rows:
            result.append({
                "id": row[0],
                "first_name": row[1],
                "last_name": row[2],
                "email": row[3]
            })
        return result
    except Exception as e:
        print(f"API Error (GET /personal-details/search): {e}")
        raise HTTPException(status_code=500, detail="Error occurred while searching for person.")

@app.post("/personal-details")
def add_person(person: PersonalDetailsCreate):
    try:
        new_id = create_person(person.first_name, person.last_name, person.email)
        return {
            "message": "Record created successfully",
            "id": new_id
        }
    except Exception as e:
        print(f"API Error (POST /personal-details): {e}")
        # Returning 400 for generic creation errors; in a real app, you might distinguish between 400 and 500
        raise HTTPException(status_code=400, detail=f"Failed to create record: {str(e)}")