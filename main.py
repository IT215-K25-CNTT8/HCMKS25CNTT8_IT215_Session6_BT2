from fastapi import FastAPI, HTTPException, Query

app = FastAPI()

# ======================
# Dữ liệu ban đầu
# ======================
students = [
    {"id": 1, "code": "SV001", "name": "Nguyen Van A", "email": "a@gmail.com", "age": 20},
    {"id": 2, "code": "SV002", "name": "Tran Thi B", "email": "b@gmail.com", "age": 22},
    {"id": 3, "code": "SV003", "name": "Le Van C", "email": "c@gmail.com", "age": 18}
]

# ======================
# CREATE
# ======================
@app.post("/students", status_code=201)
def create_student(student: dict):
    # validate
    if student["name"] == "":
        raise HTTPException(status_code=400, detail="Name cannot be empty")
    if student["email"] == "":
        raise HTTPException(status_code=400, detail="Email cannot be empty")
    if student["age"] <= 0:
        raise HTTPException(status_code=400, detail="Age must be > 0")

    # check trùng code
    for s in students:
        if s["code"] == student["code"]:
            raise HTTPException(status_code=400, detail="Code already exists")

    new_student = {
        "id": len(students) + 1,
        "code": student["code"],
        "name": student["name"],
        "email": student["email"],
        "age": student["age"]
    }

    students.append(new_student)
    return new_student

# ======================
# READ ALL + SEARCH/FILTER
# ======================
@app.get("/students")
def get_students(
    keyword: str = Query(None),
    min_age: int = Query(None),
    max_age: int = Query(None)
):
    result = students

    if keyword:
        result = [
            s for s in result
            if keyword.lower() in s["name"].lower()
            or keyword.lower() in s["code"].lower()
            or keyword.lower() in s["email"].lower()
        ]

    if min_age is not None:
        result = [s for s in result if s["age"] >= min_age]

    if max_age is not None:
        result = [s for s in result if s["age"] <= max_age]

    return result

# ======================
# READ ONE
# ======================
@app.get("/students/{student_id}")
def get_student(student_id: int):
    for s in students:
        if s["id"] == student_id:
            return s
    raise HTTPException(status_code=404, detail="Student not found")

# ======================
# UPDATE
# ======================
@app.put("/students/{student_id}")
def update_student(student_id: int, student: dict):
    for i in range(len(students)):
        if students[i]["id"] == student_id:

            # validate
            if student["name"] == "":
                raise HTTPException(status_code=400, detail="Name cannot be empty")
            if student["email"] == "":
                raise HTTPException(status_code=400, detail="Email cannot be empty")
            if student["age"] <= 0:
                raise HTTPException(status_code=400, detail="Age must be > 0")

            # check trùng code (trừ chính nó)
            for s in students:
                if s["code"] == student["code"] and s["id"] != student_id:
                    raise HTTPException(status_code=400, detail="Code already exists")

            students[i] = {
                "id": student_id,
                "code": student["code"],
                "name": student["name"],
                "email": student["email"],
                "age": student["age"]
            }
            return students[i]

    raise HTTPException(status_code=404, detail="Student not found")

# ======================
# DELETE
# ======================
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for i in range(len(students)):
        if students[i]["id"] == student_id:
            deleted = students.pop(i)
            return deleted

    raise HTTPException(status_code=404, detail="Student not found")