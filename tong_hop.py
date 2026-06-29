from fastapi import FastAPI, HTTPException, Path
app = FastAPI()
courses = [
    {
        "id": 1,
        "code": "PY101",
        "name": "Python Basic",
        "level": "beginner",
        "price": 1500000
    },
    {
        "id": 2,
        "code": "FA101",
        "name": "FastAPI Basic",
        "level": "beginner",
        "price": 2000000
    },
    {
        "id": 3,
        "code": "JS201",
        "name": "Advanced JavaScript",
        "level": "advanced",
        "price": 2500000
    }
]
@app.get("/health")
def health_check():
    return {"message": "API is running"}
@app.get("/courses")
def get_courses():
    return courses
@app.get("/courses/{course_id}")
def get_course_detail(course_id: int = Path(..., gt=0)):
    for course in courses:
        if course["id"] == course_id:
            return course
            
    raise HTTPException(status_code=404, detail="Khóa học không tồn tại")